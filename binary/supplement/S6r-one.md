# The four closest binary families on the split side

30 December 2026 · Research proof for review

I work in either characteristic with residue field of order two, prime $t$ and the additive character of conductor ideal $\mathfrak p_F$. I use the quartics of [S6q-matrix §4](S6q-matrix.md) and [S6q-repeated §1](S6q-repeated.md), with $W(R_i)=1$ for the symplectic lifts, possible by the unramified quadratic twist. Take $U$ to be one of the four ordinary quartics. Set $a=0$ for the towers, $a=1$ for the monomials and
$$
 u^4=t(1+au+u^3),\qquad A=u^{-3},\qquad s=\theta_U(1+u).
$$
In test order $R_0,R_1,C_+,C_-$ the values of $s$ are $1,-1,\mathrm i,-\mathrm i$. Put $w_\pm=\exp(\mp 2\pi\mathrm i/16)$ for the monomial shifts. The rank-eight family nearest $U^\vee$ has critical index one. Write $P$ for its root against the ordinary $Y$ and $W$ for its standard root, with centered lifts. My formulas are

| $U$ | $Y$ | Pair Swan | Invariant |
|---|---|---:|---|
| Any | $U^\vee$ | 19 | $P^2/W=W(Y)^2$ |
| $R_e$ | $R_{1-e}$ | 20 | $P/W^2=-1$ |
| $C_\pm$ | $C_\pm$ | 20 | $P/W^2=s$ |
| $R_e$ | $C_\pm$ | 22 | $P/W=(-1)^e w_\pm^{-2}$ |
| $C_\pm$ | $R_i$ | 22 | $P/W=(-1)^i s$ |

## 1. An octic and two lines

Use degrees in **eighth steps**. Thus $A$ has degree $-6$. Write $Z=P_A(X)$ for its monic quartic polynomial, $\lambda$ for the coefficient of $X^3$ on the quartic block, and take the octic companion $B$ of
$$
 F(X)=Z^2-t^{-4}X .
$$
Use the basis $f_0+Z f_1$ with reduced quartic coefficients, of offsets $0,-19$. Write $\gamma=A I_2$. The new parameter differs from $\gamma$ by
$$
 E=B-\gamma=\begin{pmatrix}0&t^{-4}e_1\lambda\\ e_0\lambda&0\end{pmatrix},
 \qquad e_j=X^j.
$$
Both off-diagonal entries have degree $-1$. The initial relation $Z^2=t^{-4}X$ gives a graded field because the right hand side has degree $-38$, twice an odd number, and the quartic grades are even. Thus the eight grades are generated, the endpoint is $1/8$ and the transferred predecessor character is the one of $U$, with perturbation $\psi(\operatorname{tr}(E\,\cdot\,))$ on increments. See [Ueda R, Proposition 6.8 and Lemma 6.9](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=27) and [S6-models §1](S6-models.md). This constructs the required index-one class for each predecessor. Its nearest ordinary test is the dual of that predecessor. The constant coefficient of $Z$ is $-t^{-3}$ and the trace of $B$ is twice the integral trace of $A$.

Here is how I keep the weak action at the half index. Use the operators of [S6-one-standard §2](S6-one-standard.md),
$$
 A(x)=\psi(-\operatorname{tr}(B X_x))\,\Lambda(1+X_x)
$$
for the binary mask $x$ of an increment $X_x$ of degree at least three on the eight grades. The parentheses distinguish the operator from the coefficient $A$. Their product law has exponent $f(x,y)=\sum_i x_{i+3}y_i$, with indices modulo eight. The masks constant on each parity have trivial operator. For each parity separately the four binary entries give a commuting elementary abelian group, with the constant mask acting trivially. Their commutator pairing across the parities is perfect after quotienting by the constants, since its kernel requires $x_{i+3}=x_{i-3}$ for every $i$. They generate the full Heisenberg quotient since the principal centralizer and degree-four groups are already strict.

The group of masks mapping the second block to the first will be called upper, the opposite group lower. In the dimension-eight inducing space choose unit vectors $r,l$ on the upper and lower fixed lines respectively. Each fixed line has dimension one by the perfect pairing, and $|\langle r,l\rangle|=1/\sqrt8$ by averaging. Choose phases so their inner product is positive. The Whittaker functional restricted to this space is proportional to $\langle r,\cdot\rangle$, since an upper shear in these blocks is upper unitriangular in the monic flag and the trace correction removes its Whittaker character. Use $l$ as input vector.

Any field translation $g\in F[B]^\times$ conjugates the normalized mask operators by the rotation given by its degree. This follows by commutation with $B$ and the unique nonzero scalar on each binary grade. Hence an even shift preserves the two lines, and an odd shift swaps them. Unitarity and their positive overlap give the **same phase** on both transitions in either case. Denote it by $\eta(g)$. This is a character, and on field principal units it is the simple character. In particular the phase of the forward coefficient of $g$ is $\eta(g)$ even when the magnitude changes.

I use $\eta(B^{-1})=W$. Indeed the standard integral in S6-one-standard §2 gives the operator $\sum_x A(x)^{-1}$ times $\Lambda(B^{-1})$, up to a positive factor and the trace phase, here one. Its first factor has positive expectation on $r$. Only constant lower components can contribute by the commutator pairing. For zero lower component the sixteen upper masks contribute one each. For the nonzero constant lower component they contribute the signs of the sum of the four upper bits, with total zero. Thus the expectation is sixteen. This fixes the phase without extracting a fourth root.

## 2. The pivot

In [R, (7.4), (7.9), (7.12)–(7.13)](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=39) use the coefficient $D=A$ of $Y^\vee=U$. The map $L'$ is projection onto the first block. At the meeting the octic has its initial groups. For the reverse column $v=(v_0,v_1)^t$, $1+vL'$ is lower triangular with diagonal $1+v_0,1$. The first diagonal action cancels the test action on $(1+v_0)^{-1}$. The lower shear acts on $l$ by its trace character. This holds for the lower centralizer part by transfer and the perturbation by $E$, for a degree-three increment by the defining lower fixed line, and for all deeper increments by the strict trace. In elimination the lower entry stays $v_1$ when the diagonal is factored on the left. Its trace is exactly the reverse graph term with opposite sign, since $L'B-AL'$ is the top right entry of $E$ on the second block. The reverse integral has positive phase after removing the translations.

All monic and central signs are one by the even ranks, integral traces and centered binary characters. The translations are $T=Z(B)$ and $S=F(A)=-t^{-4}A$. As $T^2=t^{-4}B$, the squared phase of its inverse is $W$. The dual test action on $S$, squared, is $W(Y)^2$ by the strict quartic standard integral and duality. This proves the first row.

## 3. Comparing with two copies for the other tests

Use as reference the repeated supercuspidal of [S6q-repeated](S6q-repeated.md) for $U$, with $\alpha=1$. Its cyclic polynomial is $F_0=Z^2$, companion $B_0$, and it has standard root $W_0=W(U)^2$. For a disjoint test write $D$ for the coefficient of $Y^\vee$. Take the common cut at $1/4$ for the other test in the same group and $1/2$ for the two opposite tests. In the $Z$ frame the second offset is now $-20$ or $-22$. Both initial relations are $Z^2$ there, with the test displacement nonzero. The test polynomial at $1/4$ is specified in §4.

I compare the reverse integrals as in [S6q-opposite §2](S6q-opposite.md), with the following change for the earlier cut at $1/8$. At that cut the repeated space has the transferred strict character perturbed by $B_0-\gamma$, by [R, proof of Proposition 18.18, steps 4–5](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=128). Use its projected vector from the initial small cut. Its Whittaker value is unchanged. On each lower weak shear the Whittaker evaluation on that vector is unchanged as well, by (7.4). Indeed the lower entry satisfies every earlier weak bound, and at the small cut it is a lower strict shear of trivial character by 18.18(i). For a block lower triangular weak element the diagonal entries at $1/8$ are already strict, with the same transferred diagonal action on both spaces.

On the full space the previous lower calculation on $l$ therefore gives the ratio of normalized evaluations on any such lower triangular $h$ as
$$
 \psi(\operatorname{tr}((B-B_0)(h-1))).
$$
The difference $B-B_0$ has only a top right last column and degree $-1$ at $1/8$, rising to zero or two at the meeting. For $g=1+vL'$ at the meeting, eliminate the upper block on the left and carry the lower triangular part back to $1/8$ using (7.4). The common upper character cancels. The omitted product of the two increments pairs trivially with $B-B_0$ by degree. This gives the displayed ratio with $h$ replaced by $g$, cancelling exactly the change in the graph. Here $L'$ is common since the same monic basis is used on both spaces. The field translations commute with the successive projectors. Thus the normalized answers differ from the reference only by the ratios of the two translation actions, after removing the relevant powers of the standard roots.

## 4. The test at Swan 20

Take $P_D=Z+t^{-1}X^2$. In the quartic powers basis $D=A-t^{-1}e_2\lambda$. On the common quartic group the new character is the old one multiplied by the trace perturbation of $D-A$. This changes the sign on $1+tA$ since $\operatorname{tr}((D-A)tA)=-1$ and preserves the strict character. Thus the test companion is the other character of the same second digit, as in [S6q-repeated §6.1](S6q-repeated.md). Its direct first-digit value satisfies
$$
 \theta_D(1-t^{-2}D^{-3})=\theta_U(1-t^{-2}A^{-3})=s.              \tag{1}
$$
Indeed the latter increment agrees with $u$ through the second quartic digit, and the third has trivial character. For the first equality the perturbation on the old argument changes the sign. Changing the argument to the new one changes the sign back. To see this put $x=tA$, $x'=tD$. The unit increment $t^{-2}A^{-3}$ is $t x^{-3}$. Its change has degree at least six, with the same degree-six symbol as $x'-x$ after taking trace against $A$. More explicitly, pairing the derivative of $t x^{-3}$ with $A$ gives $-3\operatorname{tr}(t x^{-4}A(x'-x))$ by cyclicity. The factor $t x^{-4}$ has leading one. Higher variations and inverse-unit corrections pair to positive degree. Thus the residual trace is again one. Negating an increment here has no effect since two has degree at least eight in mixed characteristic.

On the test side the quotient of translations is $F(D)/F_0(D)=1-t^{-2}D^{-3}$, with direct action $s$. On the first side
$$
 T=t^{-1}B^2(1+z),\qquad z=t B^{-2}Z(B).
$$
The reference translation evaluates at $A$ to $t^{-1}A^2$. After normalization by the standard roots squared it remains to evaluate $\theta_B(1+z)$ inversely.

For detail put
$$
 z_0=\begin{pmatrix}0&t^{-3}A^{-1}\\tA^{-2}&0\end{pmatrix}.
$$
Then $z-z_0$ has degree at least six. Indeed multiplication by $Z(B)$ on the first block is the identity into the second, on the second block it is $t^{-4}A$ into the first with a carry $t^{-4}e_0\lambda$ into the second. The carry gains five steps, as does replacing $B$ by $\gamma$ in the inverse powers. The constant-block determinant of $1+z_0$ over $F[A]$ is $1-t^{-2}A^{-3}$. Also $\operatorname{tr}(Ez_0)=2t^{-3}\lambda(A^{-1}e_0)$ is invisible. Thus the action on $1+z_0$ is $s$. The strict correction to $1+z$ contributes a minus sign since
$$
 \operatorname{tr}(B(z-z_0))\equiv
 t\operatorname{tr}(B^{-1}Z(B))\equiv1\pmod{\mathfrak p_F}.
$$
For the last congruence compare $B$ to $B_0$. The nonnegative powers through degree three have unchanged traces by the characteristic polynomials, and $\operatorname{tr}(B_0^{-1}Z(B_0))=0$. The change of inverse trace is $t^{-4}/t^{-6}=t^2$ by the linear and constant coefficients, and the multiplier is $tZ(0)=-t^{-2}$. This proves $\theta_B(1+z)=-s$.

The ratio of normalized answers is therefore $s/(-s)=-1$. The repeated values were $1$ for the towers and $s^{-1}$ for the monomials. This proves the two Swan-20 rows.

## 5. The opposite tests at Swan 22

Let $P_D$ be the other binary polynomial in the models of §1 with $a$ replaced by $1-a$. Put $Q(X)=t^2(P_D(X)-Z)/X$, a polynomial since the constants agree. By [S6q-matrix §3](S6q-matrix.md) its constant term has residue one and its other terms are integral multiples of $tX,(tX)^2$. In particular $Q(B)$ is a unit. The ratio $F(D)/F_0(D)=1-t^{-4}D/Z(D)^2$ starts at the third quartic unit digit and has trivial action.

Now $T=t^{-2}B Q(B)(1+h)$, with $h=t^2 B^{-1}Z(B)/Q(B)$ of degree three. The action on $Q(B)$ equals the repeated action on $Q(A)$. Indeed $Q(B)-Q(\gamma)$ has degree at least seven, and $E$ has zero trace against diagonal increments. For $h$ use the off-diagonal centralizer approximation obtained by replacing $B$ by $\gamma$ outside $Z(B)$, and dropping the carry of §4 in $Z(B)$. The error has degree at least eight. The determinant of one plus the approximation starts at the third quartic digit. The perturbation by $E$ pairs to positive degree. Thus $\theta_B(1+h)=1$.

The inverse action of $B$ supplies $W$, just as the simultaneous action of $A^{-1}$ supplies $W_0$ in the reference. The two normalized answers are identical. The mixed rows of S6q-repeated give the final two entries of the table.
