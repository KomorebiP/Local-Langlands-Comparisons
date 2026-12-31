# The eight index-three families on the split side

30 December 2026 · Research argument for review

Use the two marked lines of [S6r-one §1](S6r-one.md) and the quartic character conventions of [S6r-five §2](S6r-five.md). Degrees are in eighth steps. The critical-index-three entries have two tests in their own binary group at pair Swan 21 and the other two at Swan 22. Write $a=0$ for the group of towers and $a=1$ for the group of monomials. I use $Y_0,Y_1$ in the order $R_0,R_1$ or $C_+,C_-$. Put $U=Y_0^\vee$ and $s=1$ or $-\mathrm i$, respectively. Write $w_\pm=\exp(\mp2\pi\mathrm i/16)$, so $W(C_\pm)=w_\pm$ and $W(R_i)=1$ with the indicated lifts.

## 1. The formulas

Let $B$ be the coefficient below and $\theta$ its full simple character. Use the bit $b$ of the index-three row in [S6-models](S6-models.md) and the unit value
$$
 x=tB,\qquad d=t^3 B^4-1-a x,\qquad h=d/x,\qquad L=\theta(1+h).
$$
For the standard root $W$ put $I=W^4$, equal to $-1$ unless $(a,b)=(1,0)$, when $I=1$. At fixed $a,b$, the two possible values of $L$ are the square roots of $(-1)^{a(1-b)}I^{-b}$. With $P_Y$ the pair root of the centered large row against the ordinary test $Y$, I obtain
$$
 \boxed{\displaystyle
 \frac{P_{Y_0}^2}{W^3}=W(Y_0)^6 L^{-b},\qquad
 \frac{P_{Y_1}}{P_{Y_0}}=\left(\frac{W(Y_1)}{W(Y_0)}\right)^3
                     L^{2b-1}s^{1-b}.}                           \tag{1}
$$
On the opposite group let $m=\theta_{Y^\vee}(1+tD)$ for the usual polynomial of [S6r-five (3)](S6r-five.md). The two remaining values are
$$
 \boxed{\displaystyle
 \frac{P_Y}{W} = L^{-1}m^{1-b}
 \begin{cases}
    w_\pm^{-2} & a=0,\ Y=C_\pm,\ m=(\pm\mathrm i)^{-1},\\
    (-1)^i s   & a=1,\ Y=R_i,\ m=(-1)^i .
 \end{cases}}                                                    \tag{2}
$$
In particular each of the four pairs left tied by the unequal tests separates by the ratio in (1).

## 2. Companion and field units

Put $Z=X^4-a t^{-2}X-t^{-3}$ and take the companion of
$$
 F=Z^2-b t^{-1}X^2 Z-t^{-3}X^3 .                                 \tag{3}
$$
This is the characteristic polynomial of the corresponding mask model of S6-models, by determinant expansion. On the two quartic blocks $f_0+Z f_1$ the second offset is $-21$. Write $A$ for the companion of $Z$, $\gamma=A I_2$ and $\lambda$ for extraction of the last quartic coefficient. Then
$$
 B-\gamma=E=\begin{pmatrix}
 0&t^{-3}e_3\lambda\\ e_0\lambda&b t^{-1} e_2\lambda
 \end{pmatrix},\qquad e_i=X^i.
$$
The two off-diagonal terms have degree $-3$, the diagonal correction has degree at least $-2$. In (3) the middle term is of strictly higher degree at this cut. The remaining graded relation is quadratic over the even grades with constant of degree $-42$, so gives a graded field with all eight grades. It yields the simple parameter at cut $3/8$ by [Ueda R, Proposition 6.8](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=27). I take the transfer of the character of $U$ perturbed on the strict group at this cut by $\psi(\operatorname{tr}(E\,\cdot\,))$, using R, Lemma 6.9. The terminal strict group consists of the quartic centralizer increments of degree at least two together with all increments of degree at least four. The weak group admits all increments of degree three. The full line adds the field principal units and the two extensions differ on the first digit.

These models have the required earlier bit $b$. One can see this directly in the upper test of [S6p-upper-matrix §1](S6p-upper-matrix.md) by the second characteristic coefficient $-b t^{-1}$, with the two other nonconstant digits there zero. Equivalently the quartic group and that bit are intrinsic in the earlier partition. At each fixed $a$ the two choices of $b$ give different polynomials at this digit. The prime $h$ has degree one and therefore the two full characters on each parameter differ at $1+h$. This accounts for the eight classes. The standard computation of [S6-one-standard §2](S6-one-standard.md) applies in these coordinates since the mask law and triviality on each constant parity only use the two leading cycles and the transferred strict character. In particular $\eta(B^{-1})=W$ as in S6r-one §1 since $\operatorname{tr}(B)=0$, where $\eta$ denotes the phase on the two marked lines.

I record the unit calculation. From (3),
$$
 d^2=x^3+b x^2 d,\qquad h^2=x(1+b h),\qquad
 I^{-1}=\theta(1+a x+d).
$$
The last identity removes the central power of $t$ from $B^4$. The character on $1+x$ is $(-1)^a$. In fact on $1+t\gamma$ the transferred value is $s^2=(-1)^a$ and the perturbation is the sign of $t\operatorname{tr}(E\gamma)$, of residue $b$. Replacing $t\gamma$ by $x$ adds $tE$ of degree at least five. Its strict sign is that of $t\operatorname{tr}(BE)$, with the same residue since $tE^2$ has positive degree. Thus the two extra signs cancel.

Products involving $dx$ of degree five have trivial correction when evaluating $(1+a x)(1+d)$, since
$$
 \operatorname{tr}(Bdx)=
 t^4\operatorname{tr}(B^6)-t\operatorname{tr}(B^2)-a t^2\operatorname{tr}(B^3)
 \equiv 0\pmod{\mathfrak p_F}.
$$
For the last congruence Newton's identities in (3) give integral scaled traces with even residues. Denominator corrections have positive degree after pairing. The leading degree-three mask of $d$ is periodic, since multiplication by a field element of degree three shifts every binary grade. Thus $\theta(1+d)=\psi(\operatorname{tr}(Bd))$. Newton's identities give $\operatorname{tr}(Bd)=t^3\operatorname{tr}(B^5)-a t\operatorname{tr}(B^2)\equiv 1+ab$ in the residue field. This independently gives $I=(-1)^{1+a+ab}$. Hence $\theta(1+d)=I^{-1}(-1)^a$ and $L^2=\theta(1+x+b d)=(-1)^{a(1-b)}I^{-b}$. Terms involving two as a coefficient of a positive increment are invisible in mixed characteristic.

## 3. The two tests at the first meeting

For $Y_e$, $e=0,1$, use the dual companion $D$ of $P_D=Z-e t^{-1}X^2$. Thus $D-A=e t^{-1}e_2\lambda$. The quartic character is that of $U$ perturbed by $D-A$ on the common principal group, as in [S6r-one §4](S6r-one.md). This gives the other character when $e=1$ and leaves unchanged the value $s$ when evaluated on its **own** $1+tD$, because the strict correction from changing the argument is also $(-1)^e$. Both companions have trace zero, and $\Lambda_D(tD)=W(Y_e)$ by duality. The test displacement is strictly smaller than the separation term in the sense that $Z(D)$ has degree at least $-20$.

Here is a verification of the variable part of the reverse integral in [R (7.13)](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=41). Use the upper fixed Whittaker row and lower fixed vector of S6r-one §1. Write $L'=(1,q)$, where $q$ is reduction of the second block at $D$ and has degree at least one. Write $v=(v_0,v_1)^t$ for the column. The first block has degree at least two, with leading centralizer symbol if equality holds. The second has degree at least three. Eliminate the upper block on the left of $1+vL'$. Its upper shear has entry $v_0q(1+v_1q)^{-1}$. The remaining lower triangular matrix has entries
$$
 1+v_0-v_0q(1+v_1q)^{-1}v_1,\qquad v_1,\qquad 1+v_1 q.
$$
The upper shear supplies its Whittaker trace, the lower shear its trace by the lower fixed vector, and the two diagonal blocks act by the strict character. Dividing the lower entry on the left by $1+v_1q$ in the lower shear has no effect at the trace precision. The terms linear in $vL'$ and $L'v$ cancel the graph, using the common character on $1+v_0$ and its trace perturbation in the test. The only remaining terms under the trace are
$$
 -A v_0 qv_1+D qv_1 v_0 .
$$
Indeed $v_0 qv_1$ has degree at least six and $qv_1$ has degree at least four, so the test inverse contributes only the indicated correction from $(1+v_0)^{-1}$. These traces cancel by cyclicity and the commutation of the leading symbol of $v_0$ with $A$. Thus the integral has positive phase after the translations are removed.

For $y=tD$ the two translations satisfy
$$
 t^3 T=d-e x^2,\qquad t^6 S=-y^3(1-e(1-b)y).
$$
The phase is the inverse action of $T$ and the direct action of $S$ by the marked-line calculation and [R (7.9), (7.12)](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=40). For $e=0$ square and use $d^2=x^3(1+b h)$ to get the first part of (1). For the ratio, $x^2/d=x/h=h/(1+b h)$. Thus $\theta(1-x^2/d)=L^{1-2b}$, giving the other part of (1).

## 4. The two later tests

Now $P_D=X^4-(1-a)t^{-2}X-t^{-3}$. Compare to the repeated row for $U$ with $\alpha=1$ as in S6r-one §3. The earlier cut is now $3/8$ and the meeting is $1/2$. The difference from the repeated companion has only a last column, of degree at least $-3$ at the earlier cut and $-2$ at the meeting. In the comparison of reverse integrals the same upper elimination applies. At $3/8$ the lower shear on the octic acts by the normalized lower fixed line and its trace, and the diagonal terms by their strict characters including the new diagonal perturbation. On the repeated space the lower evaluation is unchanged back to its initial small cut by (7.4). The ratio on the earlier lower triangular matrix is therefore the trace character of the companion difference. Every terminal increment has degree at least two, so the product of two of them is invisible against this difference. The graph cancels the entire ratio as in S6r-one §3.

In $t^3T=d+(2a-1)x$ the relative unit after removal of the linear term has value $L$. For the test put $y=tD$. Here $t^6 S=y^2(1-(1+(1-2a)b)y)$ whereas the repeated polynomial gives $y^2$. The relative unit has action $m^{1-b}$. After removal of the standard factors the repeated answers are precisely those of [S6q-repeated §1](S6q-repeated.md). This proves (2).
