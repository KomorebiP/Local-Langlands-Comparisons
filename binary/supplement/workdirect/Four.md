# Six Swan-four families by a rank-four transform

We derive the arithmetic values of [S4-types, §§1 and 6](../S4-types.md) without the octic models. We use (1)–(3) of [Scalar](Scalar.md). The split integral evaluations are a separate input. Tensor products are implicit in the arguments of root numbers.

## 1. Smaller parameters

For comparisons below level one pass to equal characteristic by length one. Write $\xi$ for the binary level-one line of prime value one. It has order two and root one. For $Z$ below level one, put $\delta_Z=\det Z(t)$ and use $H_Z$ for the inverse Fourier determinant on units. Thus $W(Z\xi)=\delta_Z H_Z(1+T)$, by (3) and unramified shifts. For a regular digit $d$ over the degree-$h$ unramified extension the corresponding correction uses $\delta_Z^h$ and $f_d(T)=\prod(1+T/d^{2^i})$ over its orbit.

Center $X$ and write $W=W(X)$, $V=\mathcal F^{(\infty,0)}X$. Now $V$ has rank and Swan four and torsion number one. A digit of degree greater than one would give a nontrivial unramified self-twist. Thus $V=\xi M$ with $M$ irreducible of rank four, torsion number one and Swan $s=1,2,3$. A tame irreducible in rank four has torsion number four. Conversely these cases give one, one and four families by the Swan-one classification, [Four-revisited](../Four-revisited.md) and the line equivalence in [S7-fourier](../S7-fourier.md). Inversion and (1) give eight centered orientations per family. Since $\det M$ is unramified and $\xi^4=1$,
$$
 \delta_M=W^{-1},\qquad q=H_M(1+T)=W^2,\qquad H_X=1.
$$

Let $D_m$ be the rank-$m$ Swan-one test with center and root one and $D=D_2$. Use the other notation of S4-types. Write $N_Y$ for the transform of a centered test.

* $N_D=\xi\nu_{-1}$ by (1). Here $\nu_b$ takes the prime to $b$.
* For $P=P_0\nu_z$, $z^4=-1$, we have $W(P)=-z^2$ and $W(PD)=z^3$ by the rank-four calculation. Its transform has torsion one, rank and Swan two, so $N_P=\xi D\nu_c$. Equation (1) gives $c^2=z^2$ and (2) gives $z^3=W(P)(-c)$, fixing $c=z$.
* The remaining four rank-four Swan-two tests have torsion number two. The transform of $B_*$ with root one is $\xi T_0$ for $T_0$ tame of rank two and determinant one. For $B_i$ the transform is an unramified quadratic induction of $\xi_d\chi$ with $d\in\mathbf F_4\setminus\mathbf F_2$, $\xi_d$ of prime value one and $\chi$ tame. Indeed a binary digit leaves a tame residual since a rank-two Swan-one residual has torsion one. The determinant on units distinguishes the digits by the trace of $d$, giving $H_{B_*}(1+T)=1$ and $H_{B_i}(1+T)=-1$ as in Four-revisited §2.

## 2. Equal slopes

Write $R=W(XD)$. For centered $X$ the pair Swans and roots are
$$
\begin{array}{c|c|c}
D&4+s&R=(-1)^s W W(M)\\
B_*&8+2s&R^2\\
P_0&8+\operatorname{Sw}(MD)&W^2 W(MD)\\
B_i&16&\zeta^i H_M(1+T+T^2).
\end{array}
$$
For the first three tests substitute the transforms in (2). The determinant-one tame factor on $M$ gives $W(M)^2$. Removing the twist $z$ of $P$ leaves exponent $\operatorname{Sw}(MD)-[8+\operatorname{Sw}(MD)]=-8$, and $W(P)^4=1$.

For the last test write $b=W(B_i)$, so $b^2=\zeta^{-i}$ by [Binary-two, §1](../Binary-two.md). With the constant-coefficient sign the quadratic induction constant is $-1$. Determinant and Tate sum give
$$
 -\chi(u)=b^{-1},\qquad -\chi(u)\chi([d])^{-1}=b,\qquad \chi([d])=b^{-2}.
$$
Here $u$ is the Fourier prime. The last additive sum on principal units forces the residue $d$. Multiplying by the restriction of $\xi$ changes $d$ to $d^2$, giving line root $-b^3$. The induction sign has fourth power one. The level-one calculation for $M$ gives
$$
 W(VN_{B_i})=W^{-2} H_M(1+T+T^2)b^{12}.
$$
Now (2) contributes $W^2 b^4$ and $b^{16}=\zeta^i$.

## 3. Other slopes

For $Y=D_m$, $m=3,4$, the transform $N$ has Swan one, rank $m-1$ and determinant prime value $(-1)^{m-1}$. Then $W(\xi N)^4=1$ by (3) since the level-one character is trivial or quadratic. The repeated binary digit in $\xi N$ gives
$$
 W(XY)=W\cdot W^{-(m-1)}q^{m-1}=W^m .
$$
For $(m,w)=(3,2),(4,3)$ the transform $N$ is a line of Swan $w$. We have $W(\xi N)^4=W(N)^4$. For $w=3$ use strict twisting. For $w=2$ the Tate sum has representatives $1+a u+b u^2$, $a,b\in\mathbf F_2$. The additive sign reads $b$ and $N(1+u^2)=-1$, so after factoring $1+a u$ the $b$ signs cancel. The remaining sum is $1+N(1+u)^{-1}$ up to a common scalar. Twisting changes the plus sign to minus and the ratio has fourth power one since $N(1+u)^2=-1$. Strict twisting of $\xi N$ by $M$ is allowed since $2s/4<w$, so $W(VN)=W^{-w}W(\xi N)^4$. Equation (2) gives $W(XY)=W(Y)^8$.

Tame tests give $W^m\det Y(t^4)$ by tame twisting. At and above one the arithmetic upper formula gives $W(Y)^8$, using $H_X=1$. Transfer here uses Scalar §2 separately from the length-one calculation. Away from equal slopes the pair Swan is $\max(4m,8w)$.

## 4. Choosing a single orientation

For $s=1$ take $M=D_4\nu_{-1}$ and $W=1$. Then $\operatorname{Sw}(MD)=4$ and $W(MD)=1$. Indeed (2) on $D_4,D$ leaves $W(N_{D_4}\xi\nu_{-1})$, equal to one by $\delta_{N_{D_4}}=-1$, its trivial level-one character and the exponent three. For $s=2$ take $M=P_0$ and $W=-1$. Then $\operatorname{Sw}(MD)=3$ and $W(MD)=1$ by the rank-four orientation. In both cases $H_M=1$, $R=1$ and $W(XP_0)=1$. These give $B,C$ in order.

For $s=3$ the four primitive characters of $G_4$ are indexed by $q\in\mu_4$. Put $q^2=(-1)^a$, $a\in\{0,1\}$. They take $1+T+T^2$ to $-q^{-1}$. The formulas of S7-fourier (4) and [S7-reciprocity (1)](../S7-reciprocity.md) at rank four give
$$
 W(M)^4=W^{-3}q^a,\qquad W(MD)=W(M)^2q^2,\qquad \operatorname{Sw}(MD)=6 .
$$
Indeed the binary sum $(1+q+q^2-q^3)/2=q^a$, the lower test reads $H_D(1+aT)=(-1)^a$, and the two powers of the unramified shift on the second equality agree.

Set $u_0=q^{-1}$ and pass to the raw row $X'=X\nu_f$ with $f^8=u_0$. The new $D$-value is $R'=-f^7 W W(M)$. Its eighth power is $u_0^7 q q^{2a}=1$. The exponent seven permutes $\mu_8$, so exactly one $f$ gives $R'=u_0$. Taking fourth powers gives $W(X')=f^4 W=q^{3-a}$. The raw standard value is $u_0^{-1}$ for real $u_0$ and $-1$ otherwise. The three other values are
$$
 W(X'P_0)=(R')^2q^2=1,\qquad W(X'B_*)=u_0^2,\qquad W(X'B_i)=-u_0^{-1}\zeta^i .
$$
These are the raw $A_{u_0}$ rows. The odd exponent for $C$ occurs at $P_0$ and for $B$ at $D$. Thus the choices extend by unramified twists to all $6\cdot8=48$ centered rows.

