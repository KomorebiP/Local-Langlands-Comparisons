# Twelve split families at Swan six

We construct the four critical-index-one families and eight critical-index-three families over either characteristic with binary residue field. We use the conventions of [Six](Six.md) and the simple-type and integral inputs of [Ueda R, §§6–7 and Local input 16.1](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=27), including occurrence, the conductor formula and the joint flag identities. In particular the conclusion is conditional on those inputs. We derive the contact values directly, including the weak integral at distance $1/2$. This avoids an auxiliary comparison with a repeated supercuspidal.

Our starting points are the two marked lines in [S6r-one](../companion/supplement/S6r-one.md), the polynomials in [S6r-three](../companion/supplement/S6r-three.md) and the operator calculation of [S6-one-standard](../companion/supplement/S6-one-standard.md). We change the quartic polynomial in the index-one argument to use common coordinates throughout.

## Quartics and octics

Use eighth steps for degrees, so $t$ has degree eight. Put
$$
 Z_a(X)=X^4-a t^{-2}X-t^{-3},\qquad a\in\{0,1\}.
$$
The quartic test $Y$ enters through its dual, whose coefficient $D$ has polynomial $Z_q$. Write $y=tD$, $m=\theta_D(1+y)$, $w_Y=W(Y)$. We choose centered lifts as follows.

| $Y$ | $q$ | $m$ | $w_Y$ |
|---|---|---|---|
| $R_i$ | 0 | $(-1)^i$ | 1 |
| $C_\pm$ | 1 | $(\pm i)^{-1}$ | $\exp(\mp 2\pi i/16)$ |

Indeed $y^4=t(1+qy)$ and the strict trace gives $(-1)^q,1$ on $1+y^2,1+y^3$. The strict standard integral and duality give $\Lambda_D(y)=w_Y$, hence $w_Y^4=m^q$. The forward formula in [Reciprocal cuts, §2](../paper/split.tex) applied to the ordinary coefficient $-D$ gives $H_{Y,1}(1+T)=m(-1)^{1+q}$. Its inverse is the Fourier line value, respectively $-1,1,i,-i$ in the order of the table. These four values distinguish the quartics and exhaust their coprime count. This also fixes the real ordering without an identification by towers. A quartic coefficient in characteristic two may be inseparable here. The field, power basis and matrix trace constructions apply as in R, Proposition 6.8.

Fix $a$ and abbreviate $Z=Z_a$. Take the quartic companion $A$ of $Z$, its character that of $Y_0^\vee$, and write $s=\theta_A(1+tA)$. At index one allow either test of group $a$ as $Y_0$ and call the other $Y_1$. At index three use the order $(R_0,R_1)$ or $(C_+,C_-)$. Take the octic companion $B$ with polynomial
$$
 F=\begin{cases}
 Z^2-t^{-4}X & r=1,\\
 Z^2-bt^{-1}X^2Z-t^{-3}X^3 & r=3,\quad b=0,1 .
 \end{cases}
$$
Set $b=0$ at $r=1$. The frame $f_0+Zf_1$ uses quartic weights $0,-6,-12,-18$ and second offset $-18-r$. Write $e_j=X^j$ and let $\lambda$ extract the last quartic coefficient. Then
$$
 B=\begin{pmatrix}A&M\\ N&A+J\end{pmatrix},\qquad
 N=e_0\lambda,\quad
 (M,J)=\begin{cases}
 (t^{-4}e_1\lambda,0)& r=1,\\
 (t^{-3}e_3\lambda,bt^{-1}e_2\lambda)&r=3 .
 \end{cases}
$$
The leading quadratic relation over the even grades has nonzero constant of degree $-2(18+r)$ and its root has odd degree. This gives a graded field. By R, Proposition 6.8 and Lemma 6.9 the octic is totally ramified of critical depth $r/8$, and the full simple character $\theta$ uses the transfer from $\gamma=A I_2$ perturbed by $E=B-\gamma$ on the strict group at this cut. The positive centralizer increments in that group have degree $>r/2$, and arbitrary increments of degree at least four belong to it. Field units extend the character, with two choices at $r=3$ since the intersection then begins at the second field digit. At $r=1$ the extension is unique. We center at $t$.

## The inducing space and the standard factor

Write $\Lambda$ for the inducing representation. For a degree-three increment $H$ with binary source mask $h$ put
$$
 A_h=\psi(-\operatorname{tr}(BH))\Lambda(1+H).
$$
Changing the lift by degree four costs nothing after the strict trace. Keeping degree-six products gives $A_hA_j=(-1)^{\sum h_{i+3}j_i}A_{h+j}$ on the eight cyclic grades. Parity-constant masks have $A_h=1$. They lift to off-diagonal quartic centralizer maps, whose determinant correction starts at the third quartic digit, of trivial character. The remaining perturbation cancels the trace correction. Products and lift changes use relative precisions below eight in both characteristics.

The upper and lower masks on opposite parities commute within each set and pair perfectly modulo their constants, by the radical equations $h_{i+3}=h_{i-3}$. They generate the Heisenberg quotient since the centralizer part is strict. Thus the dimension is eight. The upper and lower fixed lines have unit vectors $u,l$ of positive overlap $1/\sqrt8$, by averaging the eight translates of $u$ by lower masks. By R, Lemma 7.3 the Whittaker row on this space is nonzero and proportional to the inner product with $u$, since upper masks lift to upper shears in a monic frame. Use $l$ for the initial vector. Field translations rotate grades, so even shifts preserve the two lines and odd shifts exchange them. Positive overlap forces the same phase on both transitions. The phases give a character $\eta$ extending $\theta$ on principal field units.

For the standard value $W$ we have $\eta(B^{-1})=W$. Indeed the [strict Godement–Jacquet integral](../paper/standards.tex) on fourth increments has Fourier support $B(1+\mathfrak P^3)$ and leaves, up to a positive scalar, $(\sum_h A_h^{-1})\Lambda(B^{-1})$ since $\operatorname{tr} B=0$. This is scalar by the functional equation. Its expectation on $u$ has the asserted phase. Only constant lower components survive, the zero component giving sixteen and the nonzero constant giving zero by summation over the upper bits.

Put $x=tB$, $d=t^3 Z(B)$ of degree $6-r$ and $I=W^4$. Then
$$
 \theta(1+x)=(-1)^a,\qquad
 I=\begin{cases}(-1)^a&r=1,\\(-1)^{1+a+ab}&r=3.\end{cases}
$$
On $1+t\gamma$ the transferred value is $s^2$ times the sign from $t\operatorname{tr}(E\gamma)$. Replacing $\gamma$ by $B$ in the argument contributes the same sign since $tE$ has degree at least five and $tE^2$ has positive degree. For $I^{-1}=\theta(1+ax+d)$ we may multiply the two unit values separately. Newton recurrence gives
$$
 (\operatorname{tr}(Bd),\operatorname{tr}(Bdx))=
 \begin{cases}(0,0)&r=1,\\(5+3ab,\,2tb^3+4b)&r=3.\end{cases}
$$
Thus the cross correction is trivial and $1+d$ has the indicated trace sign, including at degree three by the parity-constant mask rule. At $r=3$ put $h=d/x$ and $L=\theta(1+h)$. Then $h$ is a prime, $h^2=x(1+b h)$ and
$$
                 L^2=(-1)^{a(1-b)}I^{-b}.
$$
Both square roots occur. At $r=1$ put $L=1$. Here $\theta(1+d/x)=1$ since its degree is three and $\operatorname{tr}(Bd/x)=t^{-1}\operatorname{tr}(d)=0$.

The unequal tests give
$$
 H_{X,1}(1+T)=(-1)^{a+b},\qquad
 H_{X,1}(1+T^3)=1,\qquad \alpha=0,\qquad q_\pm=(-1)^{1+b}.
$$
Indeed the coefficients of $F$ give the scaled digits $h_2,h_3,h_4=b,0,0$ of [S6p-upper-matrix](../companion/supplement/S6p-upper-matrix.md) and $e_1,e_2,e_4,e_5=0,a+b,0,0$ of [Six](Six.md). In the cubic test the large unit has increment $t^{-2}B^{-3}=x/(1+ax+d)$. Its character equals that on $1+x$. The second power of $1+x$ has trivial character, $1+x^3$ has trivial strict trace by the even leading multiplicity, and $dx$ has the trivial correction computed above. Higher products have degree above six. The small unit therefore supplies $(-1)^{1+a+b}$ by the unequal-level formula.

## A direct evaluation of the moving reverse integral

Let the separation be $k/8$. For $r=1$ take $k=1,2$ at $Y_0,Y_1$, for $r=3$ take $k=3$ at either, and on the opposite group take $k=4$ in both cases. Use the original $D$ for $Y_0$ and the opposite group. For $Y_1$ take the companion of $Z-t^{-1}X^2$. Its difference from $A$ is $\Delta=t^{-1}e_2\lambda$ of degree $-2$. The test character on the common quartic group differs from the predecessor by $\psi(\operatorname{tr}(\Delta\,\cdot\,))$, changing sign on $1+tA$. Changing the argument to $1+tD$ changes sign back by the strict trace of $Dt\Delta$. Hence $\theta_D(1+tD)=s$ in this modified model, while $(tD)^4=t(1+a tD+(tD)^2)$ gives $w_{Y_1}^4=(-1)^a s^a$. The additional second coefficient contributes one extra logarithmic sign to $H_{Y_1,1}(1+T)$, so the modified model gives precisely the other test, including for $a=0$.

Use offset $-18-k$ at the meeting. At $k=r$ the octic relation has nonzero constant and the test displacement is zero on grades. At $k>r$ the octic relation reduces to the square of the block variable and the test displacement is nonzero. Alignment on the strict group follows from the preceding perturbation for $Y_1$ and from the strict quartic trace at $k=4$. R, Lemma 7.2 and (7.6) therefore give pair Swan $18+k$.

Write $T=P_D(B)$, $S=F(D)$, $Q=Z(D)$, where $P_D$ denotes the chosen polynomial. In the reverse integral R (7.13) we have $L'=(1,Q)$ and column $v=(p,z)^t$. The quartic group on the first block and test consists of field increments of degree at least two plus all increments of degree at least four. In the rectangle, $p$ has this same bound. The second component $z$ has degree at least one for $k=1$, at least three for $k=3$, and at least two for even $k$. At degree below three its symbol is quartic-linear. These are the two recursive weak bounds $k/2,3$ in R §7.1 with the indicated offsets. In particular at $k=4$ both degree-two bits are free. The map $Q$ between blocks has nonnegative degree, with $Q=0$ at $Y_0$ and degree one at $Y_1$ when $r=3$.

Set $R=Qz$, $R'=zQ$. Eliminate on the left of $1+vL'$ the upper shear with entry $pQ(1+R')^{-1}$. The remaining lower triangular matrix has diagonal
$$
      1+p(1+R)^{-1},\qquad 1+R'
$$
and lower entry $z$. By R (7.3)–(7.4) this lower factor may be read back at the initial octic cut. Indeed the diagonal bounds persist, and the lower shift increases by $k-r$. The diagonal acts by the two predecessor characters and the perturbation from $J$. After factoring the diagonal on the left the lower shear acts on $l$ by its trace against $M$. This follows from the lower fixed line at degree three and strict trace above it. At degree one lift the centralizer component first, on which the transferred determinant is one. All these shear entries are in one off-diagonal block, so removing that component is additive. The upper shear contributes its Whittaker trace against $N$.

The exponent of the graph character in R (7.13) is
$$
 -\operatorname{tr}\big((A-D)p+QNp+Mz+(QA-DQ)z+QJz\big).
$$
The diagonal perturbation $\operatorname{tr}(JR')$ cancels exactly. The lower trace can use $z$ in place of $(1+R')^{-1}z$ since $M$ has terminal degree $k-2r$ and, whenever $Q\ne0$, the product $R'z$ has degree at least four. In the upper trace the uncancelled term is
$$
                  -\operatorname{tr}(NpR Q).
$$
Indeed $N$ has terminal degree $-k$, so every higher term is invisible. This term survives only at $k=4$. After these operations the diagonal characters and remaining graph are
$$
 \frac{\theta_A(1+p+R)}{\theta_D(1+p+R)}
 \frac{\theta_A(1+R')}{\theta_A(1+R)}
 \psi\big(-\operatorname{tr}((A-D)p+(QA-DQ)z)\big).
$$
Both $R,R'$ lie in the common quartic lattice. If $Q\ne0$ they are conjugate by $Q$ and give equal $\theta_D$ values, since $Q$ is a field translation for $D$. Their difference has degree at least four, as the degree-two parts when present are products of quartic field symbols. On $(1+R')(1+R)^{-1}$ the quotient of characters therefore gives precisely $\psi(\operatorname{tr}((A-D)(R'-R)))$. The denominator correction has degree at least six before pairing with $A-D$ of degree at least $-4$. Using cyclicity and $DQ=QD$ leaves the full variable factor
$$
 \chi(p+R)\,\psi(-\operatorname{tr}(NpR Q)),\qquad
 \chi(v)=\frac{\theta_A(1+v)}{\theta_D(1+v)}
                \psi(-\operatorname{tr}((A-D)v)).
$$
For $k<4$ this is one by alignment. For $k=4$ the function $\chi$ depends only on the degree-two bit, by strict trace on changes of degree four. Its value at $tA$ is $-s/m$. Indeed $D-A=\pm t^{-2}e_1\lambda$ and $\operatorname{tr}((D-A)tA)=0$. Comparing $1+tA$ to $1+tD$ by strict trace gives a minus sign from $t^2\operatorname{tr}(D^2(D-A))=\pm1$, with the first trace zero. For bits $i,j$ of $p,R$ the remaining graph sign is $(-1)^{ij}$, since $Q=\pm t^{-2}D$ and $\lambda(A^2D e_0)=1$. Both bits vary independently with equal measures. The four terms are $1,-s/m,-s/m,-1$. Thus the inverse phase of the integral at $k=4$ is $-m/s$.

## Translations and the resulting records

All monic frame and central signs are one. By R (7.4), (7.9), (7.12)–(7.13), the pair phase is the inverse phase just computed times $\eta(T)^{-1}\Lambda_D(S)$. Translation commutes with the projectors, and the marked lines have positive overlap. Ground powers of $t$ and ground units act trivially.

At $r=1$ the closest test has $T^2=t^{-4}B$, $S=-t^{-4}A$, giving $P_{Y_0}^2/W=w_{Y_0}^2$. At $Y_1$ we have $t^3T=d-x^2$ and $t^6 S=y^4(1-t/y^3)$. The latter unit has action $s^{-1}$ since $t/y^3=y/(1+ay+y^2)$. On the octic put $z_*=d/x^2=tB^{-2}Z(B)$. Then
$$
 z_0=\begin{pmatrix}0&t^{-3}A^{-1}\\tA^{-2}&0\end{pmatrix}
 \quad\text{satisfies}\quad \deg(z_*-z_0)\ge6.
$$
Indeed $Z(B)$ maps the first block identically to the second and the second to $t^{-4}A$ in the first, with carry $t^{-4}e_0\lambda$ in the second. The carry and replacing $B$ by $\gamma$ in the inverse powers each gain five degrees. The transferred determinant on $1+z_0$ is $1-t^{-2}A^{-3}$ of character $s^{-1}$, and the perturbation trace is $2t^{-3}\lambda(A^{-1}e_0)$ of zero residue. The strict correction has residue $\operatorname{tr}(Bz_*)\equiv1$ by expanding $t\operatorname{tr}(B^{-1}Z(B))$ using the linear coefficient of $F$. Consequently the octic unit has character $-s^{-1}$. We obtain $P_{Y_1}/W^2=-w_{Y_1}^4$, equal to $-1$ for $a=0$ and $s$ for $a=1$.

At $r=3$ take $e=0,1$ in the order of the two own-group tests. The translations satisfy
$$
 t^3T=d-ex^2,\qquad t^6 S=-y^3(1-e(1-b)y).
$$
Use $d^2=x^3(1+b h)$ and $x^2/d=h/(1+b h)$ to get
$$
 \frac{P_{Y_0}^2}{W^3}=w_{Y_0}^6 L^{-b},\qquad
 \frac{P_{Y_1}}{P_{Y_0}}=
 \left(\frac{w_{Y_1}}{w_{Y_0}}\right)^3 L^{2b-1}s^{1-b}.
$$
Finally on the opposite group $t^3T=d+(2a-1)x$. Relative to $y^2$, the translation $t^6 S$ has unit action one at index one and $m^{1-b}$ at index three, by substitution into $F$ modulo the third quartic unit. Therefore
$$
 \frac{P_Y}{W}=-\frac{m}{s}\, w_Y^2 L^{-1}
 \begin{cases}1&r=1,\\m^{1-b}&r=3.\end{cases}
$$
In these translations, changing the sign of a positive-degree increment is invisible because two has degree at least eight in mixed characteristic.

The nearest test distinguishes the four index-one families. For index three the group is read from pair Swan, the cubic reads $b$ and the ratio of the two Swan-21 roots distinguishes $L$. An odd pair Swan excludes an unramified self-twist of order dividing eight. Each family thus supplies eight centered lifts, separated by $W$ and the first odd-Swan pair root.

For comparison with the [unequal](../companion/supplement/swan-six-unequal.csv) and [contact](../companion/supplement/swan-six-comparison.csv) records, the index-one choices with nearest test $R_0,R_1,C_+,C_-$ give respectively R0.D, R1.D, L.Dchi, L.D. The index-three choices, with $L$ displayed by its exponent modulo 48, give the following coordinates.

| $a$ | $b$ | First exponent and record | Other exponent and record |
|---|---|---|---|
| 0 | 0 | 0, L3.0 | 24, L3.2 |
| 0 | 1 | 12, L3.3 | 36, L3.1 |
| 1 | 0 | 12, L.J2 | 36, L.J6 |
| 1 | 1 | 12, L.I0 | 36, L.I4 |

These substitutions give all 48 normalized quartic entries and both cubics, the quadratic, the line and $I$ on these twelve records. This proves simultaneous split realization under the local inputs stated at the start. The [arithmetic computation](Quadratic.md) is separate.
