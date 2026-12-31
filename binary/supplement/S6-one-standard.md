# The standard factor for the 28 torsion-one families

30 December 2026 · Research calculation for review

Use the centered convention and the arithmetic rows of [S6-wild](S6-wild.md). I compare $I=W^4$ with the explicit types of [S6-models](S6-models.md). The tables below group rows according to the quartic tests giving the smaller Swan numbers. They retain the order of the $R$ and $C$ pairs. Write $\zeta=\exp(2\pi i/8)$.

| Critical index | Nearest tests | Families | $I$ |
|---:|---|---:|---|
| 1 | One $R$ | 2 | $1$ for each |
| 1 | One $C$ | 2 | $-1$ for each |
| 3 | Both $R$ | 4 | $-1$ for each |
| 3 | Both $C$ | 4 | Two of each sign |
| 5 | All four | 16 | Each $\zeta^j$ twice |

## 1. Arithmetic

Work in equal characteristic and transfer the final factors of level $3/4$ as in [Dyadic §4](Dyadic.md). For a raw representative of determinant $d$ at $t$, centering contributes $d^{-3}$ to $W^4$, since $z^8=d^{-1}$ and the standard shift exponent is six.

For $R_e\otimes D$ choose symplectic representatives. The tensor has determinant one and is self-dual, so $I=1$. For the quartic inductions write $X=\operatorname{Ind}_{L/F}(\beta V)$ with the normalizations of S6-wild §3 and [S5-arith §4](S5-arith.md). Thus $\beta(1+u)=i$, $\beta(u)=1$. The raw determinant at $t$ is
$$
 d=\beta(t)^2\det V(t)=-\det V(t)
$$
since the permutation determinant is squared. For $D(u)$ and $D(u)\chi$ take determinant one. For the Swan-three entries choose $\det V(u)=1$, so $d=-1,+1$ for types $I,J$ respectively in the notation of S5-arith.

In all six cases the raw fourth power is one. The induction factor drops out by duality. For $D(u)$ or $D(u)\chi$, strict twisting against $\beta$ or $\beta\chi$ gives the square of a conductor-three binary line root, whose eighth power is one. For the remaining four entries use the quadratic inductions of S5-arith §4 over $L$ or over its unramified cubic. I give the details because this does not require choosing a sign of either $J$ extension.

The product of the inducing line $\mu$ with the pullback of $\beta$ has conductor four. The quadratic permutation break is one, so the pullback has break $1+2(2-1)=3$ while $\mu$ has break two. On principal units the product has order dividing four and the tame part is trivial. At the quadratic prime its order divides eight by the determinant condition on $u$ and the displayed prime equations of S5-arith §4. In fact evaluating $\mu$ at $u$ gives a sign by transfer, and $u$ is a constant times the square of the prime times a unit. The additive character over $L$ has conductor ideal $O_L$ and on the quadratic field has ideal exponent $-2$ by the different. The Tate argument therefore has valuation $-6$. Its exterior factor has fourth power one. Averaging on the second unit group leaves a single coset modulo that group. Thus the remaining factor is a fourth root too. The quadratic induction constant has fourth power one by duality.

For $J$ this first proves the cube of the raw fourth power is one by unramified induction. The original root has two-power order. Indeed apply [DH 4.2](https://publications.ias.edu/sites/default/files/Number43.pdf#page=20) to $V-\mathbf1-\det V$ against $\beta$, since $3/2<2$. The remaining line roots have two-power order by the binary conductor-three sum. This proves the claim downstairs. Consequently the centered values for the two quartic inductions nearest one $C$ are $-1$, and for the four nearest both $C$ they are $-1$ on type $I$ and $+1$ on type $J$.

Finally take $u^8=t(1+u^g)$, $g=1,3$, and $\lambda(u)=1$ of conductor $7-g$. The raw determinant on $t$ is $\lambda(1+u^g)^{-1}$ by the even permutation action. Its standard root has fourth power one. To verify the finite sums use the argument $u^{-6}$ with differential $u^{g-1}\mathrm du/(1+u^g)$, as in [S5-arith §5.1](S5-arith.md). At $g=1$ put $\lambda(1+u)=\zeta^j$ and $\lambda(1+u^3)=(-1)^l$, with $\lambda(1+u^5)=-1$. At $g=3$ put $\lambda(1+u)=i^j$, $\lambda(1+u^3)=-1$. For increasing $j$ starting at zero the raw exponents modulo eight are
$$
 \begin{array}{c|c}
 g=1,\ l=0 & 0,6,6,2,4,2,2,6\\
 g=1,\ l=1 & 0,4,6,4,4,6,2,4\\
 g=3 &4,2,4,2 .
 \end{array}
$$
The calculation in [s6_standard.py](s6_standard.py) enumerates all subset products of $1+u^j$ for $1\le j<7-g$. The centered fourth powers are thus $\zeta^{3j}$ for the first octic and $-1$ for the second.

## 2. Matrix operator at the half cut

Take $\beta,\gamma=\gamma_a$ from S6-models and write $\Lambda$ for the inducing representation, $\theta$ for its simple character. The strict group $U^4$ has trace parameter $\beta$ and $J^3=U^3$. For a binary mask $x$ put $X=[3,x]$ and
$$
 A(x)=\psi(-\operatorname{tr}(\beta X))\,\Lambda(1+X).
$$
For an increment differing by $\mathfrak P^4$ the same normalized value results because products with the difference have shift at least seven. Keeping the shift-six product gives
$$
 A(x)A(y)=(-1)^{f(x,y)}A(x+y),\qquad
 f(x,y)=\sum_{i\bmod8}x_{i+3}y_i.
$$
Here masks are added in the binary field and carries disappear since $v_{\mathfrak A}(2)\ge8$.

If $h$ is constant on each parity class, $A(h)=1$. Indeed lift its symbol to an off-diagonal element of $M$ in the staggered quartic decomposition. Its trace against $\gamma$ vanishes. The determinant over the quartic of one plus this lift differs from one by at least three quartic digits, since the two off-diagonal shifts each have degree at least three in the combined chain. The quartic character on this group is trivial because the residue trace of a scalar leading unit has multiplicity four. The remaining trace of $\beta-\gamma$ is exactly the correction in $A$. In particular the four periodic masks act trivially under $A$.

Put $T=\sum_x A(x)^{-1}$. In the formal twisted group algebra before imposing the values at periodic masks, the fourth power has coefficients $32768,32768,32768,-32768$ at masks $0,85,170,255$ and zero elsewhere. For reproducibility initialize $a_x=(-1)^{f(x,x)}$ and perform twice the replacement
$$
 a'_z=\sum_x a_x a_{x+z}(-1)^{f(x,x+z)} .
$$
This is a finite integer identity checked in [s6_standard.py](s6_standard.py). Hence $T^4=65536\,\mathrm{Id}$.

The Godement–Jacquet calculation of [S4-types §3](S4-types.md) with the inverse character on $U^4$ gives Fourier support $\beta+\mathfrak P^{-3}=\beta U^3$. The strict digits cancel, leaving the operator $T\Lambda(\beta^{-1})$ times the constant additive sign and a positive volume. The functional equation on arbitrary coefficients of the inducing space makes this product scalar. Thus its two factors commute. The trace of $\beta$ is integral. Taking fourth powers and using unitarity to remove the positive normalization gives
$$
 I=\theta(1+\Delta)^{-1},\qquad \Delta=t^3\beta^4-1 .              \tag{1}
$$
Here $\Delta$ has positive shift and lies in the parameter field, with the central factor removed by centering.

## 3. Evaluation on the explicit models

For $r=1,3$ write $Z=\beta-\gamma$, $h=t^3\gamma^4-1$, $x=(1+h)^{-1}(\Delta-h)$. The increments $h,x$ have shifts at least two and $6-r$ respectively, and the shift-three symbol of $x$ is parity-constant by the four placements computation in S6-models §1. The predecessor value at $1+h$ is $(-1)^a$ by the two identical copies of the quartic calculation in [S6-standard §3](S6-standard.md), using $t\gamma$ for the quartic prime and the second symbol $a$. The full character multiplies this by the trace sign of $Zh$. The character at $1+x$ is the trace sign of $\beta x$ by §2. Hence the exponent of $-1$ in (1) is
$$
 a+\overline{\operatorname{tr}(Zh+\beta x)}
  =\begin{cases}
 a&r=1,\\
 1&r=3,\ a=0,\\
 b&r=3,\ a=1 .
 \end{cases}                                                     \tag{2}
$$
For $r=5$, $\Delta$ is a prime by its first symbol. The four extensions in S6-models vary (1) over all fourth roots of the sign
$$
 \psi(\operatorname{tr}(\beta\Delta^4))=(-1)^b .
$$
Indeed $(1+\Delta)^4=1+\Delta^4$ through shift six and $U_K^1/U_K^3$ is cyclic of order four generated by the class of $1+\Delta$.

For explicit verification of (2) and the last sign, store a shift $j$ by its eight source digits $x_i$. The product with shift $k$ of digits $y_i$ has degree $j+k$ and digits $x_{i+k}y_i$. Add modulo two and take the trace by summing degree-zero digits. Only shifts through six of the unit expressions are needed, so replace $(1+h)^{-1}$ by $1+h+h^2+h^3$. These are the operations in the function called `symbols` in the linked script. They work in either characteristic since throughout the needed relative precision is below eight. This proves the table. In the torsion-one case the standard value separates only four of the eight lifts. An odd pair exponent would resolve the remaining sign after the corresponding pair value is established.
