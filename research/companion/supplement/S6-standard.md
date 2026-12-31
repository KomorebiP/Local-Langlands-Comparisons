# Standard factors for all seventy torsion-two families

30 December 2026 · Research calculation for review

I refine the conductor comparison of [S6-top-matrix](S6-top-matrix.md) and [S6-two](S6-two.md). Use an additive character of conductor ideal $\mathfrak p$, centered determinant or center, and the four ordered quartic tests $R_0,R_1,C_+,C_-$. For each conductor vector the multiset of
$$
 I=W^4
$$
on the split side agrees with [S6-two §7](S6-two.md). Here $W$ is the standard root. This gives simultaneous standard and conductor matching for all 280 centered lifts. The higher pair roots are a further problem.

## 1. A formula at the strict cut

Let $\mathfrak A$ have period four with two-dimensional grades. Use $U^j=1+\mathfrak P^j$. The stratum index is three. Suppose $B$ gives the strict trace character on $U^2$ and has initial invertible shift $-3$. It suffices to take a representative modulo $\mathfrak P^{-1}$. On the type space the standard calculation gives
$$
 W^4=\text{action of }Z=t^{-3} B^{-4}.                              \tag{1}
$$
Here are details including why the choice of representative works. Use the inverse strict character on $U^2$ as test function in the Godement–Jacquet identity of [Standard §2.1](Standard.md). Its Fourier transform is supported on $B+\mathfrak P^{-1}=BU^2$. The linear character cancels the inverse coefficient's phase on this translate, since $B$ is itself a linearizing coefficient. The direct integral is a positive multiple of evaluation at one. For any vector in the strict eigenspace and any linear functional the resulting equality identifies the action of $B^{-1}$ on that vector, up to the additive phase $\psi(\operatorname{tr}B)$ and a common positive constant. Equivalently $B$ normalizes the eigenspace by trace cyclicity and the coefficient identity holds for all pairs of vectors there. Unitarity fixes the positive constant to one. The trace is integral, so the fourth power kills the additive phase. Centering allows the factor $t^{-3}$. This gives (1) without asking for a scalar action of an arbitrary field element on the full representation.

## 2. Full degree with residue degree two

Let $E/F$ be unramified quadratic with residue field $k=\mathbf F_4$. For these entries choose a lift of the endo-class to $E$. By [Bushnell–Henniart (2.3.1)–(2.3.2)](https://arxiv.org/pdf/1103.5316v2#page=16) the simple character on the $E$-linear centralizer is the restriction with trace additive character. Use an $E$-linear basis change on the chain to put this restriction in one of the quartic models of [S6-top §2](S6-top.md),
$$
 u^4=t(1+[a]u+u^3),\qquad B=[c]u^{-3},\qquad c\in k^\times,\quad a\in k .
$$
This is possible by the exhaustion and conjugacy in that realization. The strict characters agree in the $E$-linear order on its second group. Thus the original $E$-linear parameter differs from $B$ by an element of the $E$-linear radical power $-1$ by trace duality, and therefore also by that shift in the full order. So (1) applies on the full space. Here the actual unramified field in the original parameter has been identified with $E$, and $B$ itself need not generate that parameter field.

In (1) write
$$
 Z=[c]^{-4}Z_1,\qquad Z_1=(1+[a]u+u^3)^3 .
$$
The action of $Z_1$ is the value of the lifted simple character $\theta$ on the quartic principal units. The action of $[c]^{-4}$ is a cube root. At $c\ne1$ it runs through all three cube roots as the three residue choices vary. Indeed a tame twist on $\mathrm{GL}_8(F)$ is unavailable over the binary field, but the three extensions of the fixed full-degree type differ by characters of $k^\times$ on the unramified scalar units. This is the multiplicity-one residue datum of [Geometry-route §1.2](Geometry-route.md). Centering has no effect on units.

On $1+u^2O_{E(u)}$ use the strict trace character. The trace of $u^{-1}$ reduces to $a$ by the reciprocal polynomial, and $v_{E(u)}(2)\ge4$ in mixed characteristic. With $\Psi$ the absolute trace sign on $k$, we obtain
$$
 \theta(Z_1)^2=\Psi(ca^3).
$$
Indeed $Z_1^2-1$ has second digit $a^2$ and zero third digit. At $a=0$ we have $\theta(Z_1)=1$ since the trace at the third digit has multiplicity four. At $a\ne0$ each square root occurs twice among the four choices of $\theta$ by the free first-digit characters.

The leading grade label is $c^4$. When $c=1$ the second digit of S6-top-matrix is $a$. For example $t^3B^4=(1+[a]u+u^3)^{-3}$ has first correction $a$ in the field prime, and the return on the chain reads the sum of the second digits. Thus the following cases exhaust the nonfixed orbits.

* For $c\ne1$ take one of the two conjugate values. The four choices at $a=0$ give each cube root four times after the residue choices. For each of the three nonzero $a$ we have $\Psi(ca^3)=-1$. This gives each of $i,-i$ times each cube root six times. All these rows have constant pair Swan 24.
* For $c=1$ and $a$ nonbinary, take one value of $a$ from the conjugate pair. Each sign occurs twice and the residue choices triple these counts. The constant pair Swan is 22.
* At $c=1$ and $a=0$ the three nonfixed rows give one. At $c=a=1$ it matters which two quartic characters are exchanged. The equation for $u$ is binary. Write $\omega^2+\omega=1$ in $k$. Frobenius fixes a character exactly when its values on $1+[\omega]u$ and $1+[\omega^2]u$ are equal. These two units differ, after multiplication of the first by $1+u$, by a second digit $\omega$, up to higher terms with trivial character. Indeed every third digit has trivial character by the multiplicity four. The second digit contributes $\Psi(\omega)=-1$. Hence the two fixed characters have $\theta(1+u)=-1$, and the two exchanged ones have $\theta(1+u)=1$. Since $Z_1/(1+u)^3$ starts at the third digit, the three nonfixed rows again give one.

## 3. The repeated rows

For a fixed binary quartic use two copies of its parameter $B=u^{-3}$ over $F$ on the period-four chain. The unit $Z=(1+a u+u^3)^3$ acts through the product of the two diagonal restrictions of the transferred simple character. Thus (1) gives the square of its binary quartic value. As in §2 this equals $(-1)^a$. The two rows nearest the $R$ tests have $a=0$ and the two nearest the $C$ tests have $a=1$ by [S6-top-matrix §2](S6-top-matrix.md). This gives exactly the four singleton values $1,1,-1,-1$.

The three computations give the arithmetic multiplicities within every ordered vector. Match within each vector and each value of $I$. Any ties at this stage still require the other pair factors. For a matched pair of families, the four centered roots form the complete set of fourth roots of $I$ on both sides because the shifts act with exponent six on $\mu_8/\mu_2$. Matching $W$ fixes each lift uniquely. This proves the stated refinement of the conductor table.
