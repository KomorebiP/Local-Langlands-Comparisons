# The 112 quartic comparisons at Swan six with one self-twist

We give a common calculation of the reverse integral for the three critical indices. It uses [Ueda R, §§6–7, especially (7.4), (7.9), (7.12)–(7.13)](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=39) on each actual disjoint full pair. We avoid the comparison with a repeated octic reference. The fourth cut has a genuine two-bit sum.

## 1. Coordinates

Use the conventions of [Scalar §3](Scalar.md). Shifts are measured in eighths, so $t$ has degree eight. Write
$$
       Z_a(X)=X^4-a t^{-2}X-t^{-3},\quad Z=Z_a,\quad A=X\bmod Z .
$$
We use the quartic dual characters $\lambda_D$ in [S6r-five (3)](../S6r-five.md). For $D$ of polynomial $Z_{a'}$, put $y=tD$, $m=\lambda_D(1+y)$. In ordinary test order $R_0,R_1,C_+,C_-$ these $m$ are $1,-1,-\mathrm i,\mathrm i$ respectively. In particular $m^2=(-1)^{a'}$ and $\lambda_D(y)=W(Y)$ for the ordinary test $Y$. The character at the third quartic unit is one, and at $1+y^2$ it is $(-1)^{a'}$. Use $s=\lambda_A(1+tA)$ for the chosen predecessor. The quartic strict and weak groups in the field model agree. We use the monic coordinates throughout, including at $r=1$ where the coordinates in [S6r-one](../S6r-one.md) were different. We allow the purely inseparable predecessor at $a=0$ in characteristic two as in [R §6](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=25).

The four choices at $r=1$ use each of the four predecessors. At $r=3$ take $s=1$ or $-\mathrm i$ for $a=0$ or $1$. At $r=5$ take $a=0,s=1$. In the first two cases, when we need the other test in the same group, use $P_D=Z-t^{-1}X^2$ and perturb the predecessor character by the trace of $D-A$ on the common group. This exchanges the two characters because $\operatorname{tr}((D-A)tA)=1$. At $1+tD$ the value is again $s$ since the change of argument adds the strict trace sign once more. In particular $\lambda_D(y)=W(Y)$ still holds by the strict standard calculation with zero trace. Both quadratics $X^2$ here and all other monomials refer to the raw powers frame.

Write $B$ for the octic field companion of the indicated polynomial $F$. The choices are
$$
\begin{array}{c|c}
 r& F\\\hline
 1& Z^2-t^{-4}X\\
 3& Z^2-bt^{-1}X^2 Z-t^{-3}X^3\\
 5& Z^2-t^{-5}X(1+bt^3 Z+ctX).
\end{array}
$$
Here $b,c$ are bits. In the frame $f_0+Z f_1$ of quartic blocks the first weights are $0,-6,-12,-18$, with second offset $-18-r$. The nonzero initial term on the right in the relation for $Z^2$ has degree $-2(18+r)$ and the linear term in $Z$ is higher. The odd degree of $Z$ over the even grid gives a graded field. Ueda R, Proposition 6.8 and Lemma 6.9 give the full lines, with transferred predecessor and strict perturbation by $E=B-\operatorname{diag}(A,A)$. Explicitly $E_{00}=0$, $E_{10}=e_0\ell$, where $e_i=X^i$ and $\ell$ extracts the last coefficient. The top right block $E_{01}$ has degree $-r$, and $E_{11}$ has degree at least $-r+1$. This follows directly by multiplying the last powers column using $F$. Extension by the field principal units gives $1,2,4$ choices respectively, from the quotient by units of degree at least $(r+1)/2$.

Use $\theta$ for the simple character of $B$ and write $W$ for its centered standard root. We recall the two marked lines to specify both choices of vector. For an increment of degree three and source mask $h$, remove its trace from the action to obtain the operator $A(h)$ of [S6r-five §3](../S6r-five.md). This notation for the operator is distinct from the quartic $A$. Its product sign on $h,k$ is $(-1)^{\sum h_{i+3}k_i}$, from the degree-six crossed term. Periodic masks, constant on each source parity, act trivially after normalization. Their separate parities lift to the two quartic centralizer shears, on which the predecessor action is trivial and the perturbation is exactly the trace. The commutator radical is given by $h_{i+3}=h_{i-3}$. Thus the two parities modulo their constants pair perfectly. These six bits give the weak quotient, by the two cuts $r/2$ in the predecessor centralizer and $3$ outside it. The dimension is eight.

The upper shear fixed line is the Whittaker row, by the monic flag and R, Lemma 7.3. Take the lower fixed line as input vector. The lines have nonzero overlap $1/\sqrt8$, made positive by their phases, since the opposite fixed vector is the normalized average of the eight orthogonal translates. A field translation rotates masks, so it preserves both lines or exchanges them according to valuation parity. In either case its two scalars coincide by positivity of the overlap. They give a character $\eta$ with $\eta|_{U^1}=\theta$, $\eta(t)=1$ and $\eta(B^{-1})=W$. For the last assertion the standard integral on the fourth chain group leaves $\sum_h A(h)^{-1}$ times the action of $B^{-1}$. Its expectation on one fixed line is positive. The zero opposite component gives 16, its other periodic component gives the sum of the parity sign over all 16 masks, and all nonperiodic components have zero expectation. The trace of $B$ is zero. Thus translation on the initial vector has a nonzero forward coefficient of phase $\eta$ for either parity, as required for R (7.9).

## 2. A single graph calculation

Write $k$ for the contact in eighths. The table of possibilities is
$$
\begin{array}{c|c|c|c|c}
 r & P_D & k& \deg Q\text{ as block map} &\operatorname{Sw}\\ \hline
 1,3&Z&r&+\infty&18+r\\
 1,3&Z-t^{-1}X^2&\max(r,2)&k-2&18+k\\
 1,3&Z_{1-a}&4&0&22\\
 5&Z_{a'}&5&\ge1&23
\end{array}
$$
Here $L'=(1,Q)$, $Q=Z(D)$, by polynomial reduction. Indeed at the meeting the second offset is $-18-k$ and the test weights are the first four. The displacement has raw degree $-20,-22$ in the second and third rows respectively. The distances follow from the respective nonzero initial relations of the test or octic at the first separation. The Swan formula is [the quartic structure-function calculation](../S6-top-matrix.md). All central signs are trivial and both companions have trace zero.

For the upper rectangle in (7.13) write $v=(v_0,v_1)^t$. In each block the weak bound admits all symbols of degree at least three and the centralizer symbols of degree at least $k/2$. This is the weak recursion at the quartic predecessor and its previous scalar cut, R §6. In particular $v_0$ has degree at least two and $v_1$ has the parity of $k$. At $k=5$, $v_0$ starts at four. At $k=1$ the degree-one part of $v_1$ is a centralizer shear. At the even contacts $2,4$ both blocks start at two with independent periodic leading bits. These conditions on diagonal actions give the common quartic group $G$ with increments of degree at least four or degree two with periodic leading bit. In quartic units this is $U^1_{F[A]}(1+\mathfrak P_A^2)$ with $\mathfrak P_A$ the period-four chain radical. It is the same group for $A$ and $D$.

Set $p=v_0$, $b_1=Qv_1$, $b_2=v_1Q$. The upper, diagonal and lower factors of $1+vL'$ have upper and lower entries and diagonal blocks
$$
 f=pQ(1+b_2)^{-1},\qquad g=(1+b_2)^{-1}v_1,\qquad
 h_0=1+p-fv_1,\qquad h_1=1+b_2 .
$$
The key identity, with the order of the factors essential, is
$$
                    h_0(1+b_1)=1+p+b_1.                           \tag{6}
$$
Every diagonal block belongs to $G$. The upper shear contributes the Whittaker trace against $E_{10}$, since the block frame differs from numbered powers by a monic upper unitriangular change. For the lower triangular factors apply R (7.4) back to the initial cut. Indeed the lower block only gains degree, the diagonal degrees are unchanged and the lower bounds of the varying centralizer decrease. At the initial cut $g$ acts on the chosen lower fixed vector by the trace against $E_{01}$. This follows on centralizer shears by the perturbation rule, on degree three by the chosen fixed vector, and deeper by the strict character. These lower shears multiply additively. The diagonal acts by $\lambda_A(h_0)\lambda_A(h_1)$ times the perturbation trace of $E_{11}b_2$. For $r=5$ both increments start at four, as needed. For $r=1,3$ their degree-two periodic symbols are allowed in the strict group. On the test all increments lie in its quartic character group and its vectors on this path retain the same character line. Polynomial translations commute with the projectors, so the fixed translations are read on the initial spaces.

For an increment $z$ with $1+z\in G$ define
$$
 R_A(z)=\lambda_A(1+z)\psi(-\operatorname{tr}Az)
$$
and likewise $R_D(z)$. The graph in R (7.13) contributes $\psi(-\operatorname{tr}(BvL')+\operatorname{tr}(DL'v))$. After removing the fixed translations, its product with the two row evaluations, normalized by the positive overlap, is exactly
$$
 \psi\big(\operatorname{tr}(E_{10}(f-pQ)+E_{01}(g-v_1))\big)
 \frac{R_A(p+b_1)}{R_D(p+b_1)}
 \frac{R_A(b_2)}{R_A(b_1)}.                                      \tag{7}
$$
Indeed the diagonal perturbation cancels identically, and $\lambda_A(h_0)=\lambda_A(1+p+b_1)/\lambda_A(1+b_1)$ by (6). No approximation of a group character by a linear trace is made on its first digit.

At the meeting $\deg E_{10}=-k$, $\deg E_{01}\ge k-2r$. The $g-v_1$ term always disappears. For $k=r$ this follows from $Q=0$ at $r=1$, and from $\deg v_1\ge3$, $\deg b_2\ge4$ at $r=3,5$. For $k>r$ the difference has degree at least four, while $k-2r\ge-2$. The first term $f-pQ$ similarly disappears except at $k=4$. At $k=4$ it is enough to keep $-pQv_1Q$. If the two leading bits of $p,b_1$ are $x_0,x_1$, this contributes $(-1)^{x_0 x_1}$. Indeed the nonzero representatives of $p,Q,v_1$ on their leading grades are $tA,\ \pm t^{-2}A,\ t^3$, hence $pQv_1Q$ reduces to $A^3$ and $\operatorname{tr}(e_0\ell A^3)=1$.

The ratio $R_D(z)/R_A(z)$ depends only on the degree-two bit. On deeper increments both characters are strict and the trace is removed. On multiplying a first-digit representative by a deeper increment the crossed trace in the quotient vanishes since $\deg(D-A)\ge-4$. At $k=1,2,3$ this ratio is one, by equality or the defining perturbation of the quartic test. At $k=5$ no first digit occurs. The two arguments $b_1,b_2$ have the same leading bit when it can occur. If $Q\ne0$ they are conjugate by $Q$ which commutes with $D$ and belongs to the test field. Thus $R_D(b_2)=R_D(b_1)$ by field conjugation, and $R_A(b_2)=R_A(b_1)$ as well. For $Q=0$ this is immediate.

At $k=4$ the remaining value at the first digit is
$$
             \kappa=R_D(tA)/R_A(tA)=-m/s=s/m .
$$
In fact $\operatorname{tr}(tA^2)=\operatorname{tr}(tD^2)=0$. Comparing $tA$ with $tD$ in $R_D$ gives the crossed sign from $t^2\operatorname{tr}(D^2(D-A))$, whose residue is one since $D-A=\pm t^{-2}e_1\ell$. Higher crossed terms have positive degree. Finally $s^2/m^2=-1$. Thus the four equal-volume classes in (7) sum to
$$
   \sum_{x_0,x_1\in\mathbf F_2}(-1)^{x_0x_1}
          \kappa^{-(x_0+x_1\bmod2)}=2\kappa^{-1}.
$$
At every other cut (7) is identically one. In particular the reverse coefficient never vanishes. Taking the forward phase divided by the reverse phase gives the single formula
$$
 \boxed{P_Y=\eta(P_D(B))^{-1}\lambda_D(F(D))
                \begin{cases}s/m,& k=4,\\ 1,&k\ne4.\end{cases}}      \tag{8}
$$
Here $\lambda_D$ denotes the full extended quartic character. The second slot of R is dualized, so its use on the dual test gives the ordinary pair in (8).

## 3. Reading the four columns

Put $x=tB$ and $d=t^3Z(B)$. The residue calculations on positive increments through degree six are unchanged by changing signs, since $2$ has degree at least eight. Central scalars have character one. We spell out the translations to compare with the normalized split formulas used by [the arithmetic checker](scalar_six.py).

**Index one.** Here $d^2=tx$, with $\deg d=5$. Against the nearest test $P_D=Z$, the forward translation squared is $t^{-4}B$, and the reverse translation is $-t^{-4}D$. Thus $P_Y^2/W=W(Y)^2$.

Against $P_D=Z-t^{-1}X^2$, write $z=tB^{-2}Z(B)=d/x^2$. Removing the powers of the standard roots in (8) gives
$$
 \frac{P_Y}{W^2}=W(Y)^4\,
       \frac{\lambda_D(1-t^{-2}D^{-3})}{\theta(1-z)}.
$$
The numerator equals $\lambda_A(1-t^{-2}A^{-3})$. Indeed at the old argument the perturbation contributes $-1$ since $t^{-2}A^{-3}$ and $tA$ have the same leading digit. Changing to the new argument contributes another $-1$. In detail the first variation paired with $A$ gives the trace of $-3t^{-2}A^{-3}(D-A)$ by cyclicity. Its residue is one and all second variations and inverse-unit corrections have positive degree after pairing.

For the denominator use
$$
 z_0=\begin{pmatrix}0&t^{-3}A^{-1}\\ t A^{-2}&0\end{pmatrix}.
$$
Then $z-z_0$ has degree at least six. In fact $Z(B)$ sends the first block identically into the second and the second into the first by $t^{-4}A$ with carry $t^{-4}e_0\ell$ into the second. The carry and the replacement of $B$ by $\operatorname{diag}(A,A)$ in the inverse powers each gain five degrees. At $1-z_0$ the transferred determinant gives $\lambda_A(1-t^{-2}A^{-3})$, and the perturbation trace $2t^{-3}\ell(A^{-1}e_0)$ vanishes in residue. The strict correction has sign $-1$. Indeed
$$
 \operatorname{tr}(B(z-z_0))\equiv t\operatorname{tr}(B^{-1} Z(B))\equiv1
                       \pmod{\mathfrak p}.
$$
For the second congruence subtract the trace on the companion of $Z^2$, where the expression is zero by nilpotence and commutation. Nonnegative powers through three are unchanged. The inverse trace changes by $t^2$ from the linear and constant coefficients, and the multiplier is $-t^{-2}$. Thus $P_Y/W^2=-W(Y)^4$, as in the two Swan-20 rows of [S6r-one](../S6r-one.md).

On the opposite pair $t^3P_D(B)=d+(2a-1)x$, $t^6F(D)=y^2-ty$. The residual $d/x$ is of degree three with periodic symbol. Its strict trace is zero since $\operatorname{tr}(Bd/x)=t^2\operatorname{tr}(B^4)-8/t-a\operatorname{tr}B$, with residue zero by Newton's identity. The term $t/y$ has degree six and trivial action. Thus
$$
                       P_Y/W=W(Y)^2\,s/m .
$$
For $a=0$ this is $s W(Y)^{-2}$, because $m=W(Y)^4$ on $C_\pm$. For $a=1$ it is $s(-1)^i$ on $R_i$. The centered invariant satisfies $W^4=(-1)^a$. Indeed $\theta(1+x)=s^2$ by cancellation of the two signs on replacing $t\operatorname{diag}(A,A)$ by $tB$, and the degree-five correction $d$ in $t^3B^4$ has zero strict trace by Newton's identities. This proves all four comparisons for each predecessor.

**Index three.** Write $h=d/x$ and $L=\theta(1+h)$. Then $d^2=x^3+b x^2d$ and $h^2=x(1+b h)$. For the two tests in the same group, $P_D=Z-e t^{-1}X^2$, $e=0,1$, we have
$$
 t^3 P_D(B)=d-e x^2,\qquad t^6 F(D)=-y^3(1-e(1-b)y).
$$
Squaring the first phase at $e=0$ and dividing the two phases in (8) gives
$$
 \frac{P_{Y_0}^2}{W^3}=W(Y_0)^6L^{-b},\qquad
 \frac{P_{Y_1}}{P_{Y_0}}=
      \left(\frac{W(Y_1)}{W(Y_0)}\right)^3 s^{1-b} L^{2b-1}.
$$
Indeed $x^2/d=h/(1+b h)$. For the opposite tests
$$
 t^3 P_D(B)=d+(2a-1)x,\qquad
 t^6 F(D)=y^2(1-(1+(1-2a)b)y).
$$
Consequently $P_Y/W=L^{-1}m^{1-b}W(Y)^2 s/m$, which is [S6r-three (2)](../S6r-three.md). For the standard and field-unit values, $\theta(1+x)=s^2$ by the same two trace signs as before since $tE^2$ has positive degree. The periodic $d$ has trace sign $(-1)^{1+ab}$ and $dx$ has trivial sign. These follow by applying Newton recursion to $t^3B^5-B-atB^2$ and $t^4B^6-tB^2-at^2B^3$ respectively. Thus $I=W^4=(-1)^{1+a+ab}$ and $L^2=(-1)^{a(1-b)}I^{-b}$, with both choices occurring since $h$ is a prime.

**Index five.** Write $\rho=d$, a prime with $\rho^2=x(1+b\rho+cx)$. Here $t^3P_D(B)=\rho-a'x$ and $t^6F(D)=-y(1+(ba'+c-a')y)$. The field calculation of [S6r-five §5](../S6r-five.md) is unchanged. To reproduce it use $I=W^4=\theta(1+\rho)^{-1}$. The trace residues of $B\rho^i$ for $i=3,4,5,6$ are $b+c,b,1,0$ by Newton recursion, hence $I^4=(-1)^b$. Successive substitution in $x=\rho^2/(1+b\rho+cx)$ gives
$$
 \theta(1+b\rho+cx)^{-1}=I^{b+2c},\qquad
 \theta(1-x/\rho)^{-1}=I^{1-2b}(-1)^{bc}.
$$
Equivalently the respective sets of nonzero multiplicative digits in the factors $1+\rho^i$ modulo $\rho^7$ are
$$
 \begin{array}{c|c|c}
 (b,c)&1+b\rho+cx&1-x/\rho\\\hline
 (0,0)&\varnothing&1\\
 (0,1)&2,4,6&1,3,4,5,6\\
 (1,0)&1&1,2,4\\
 (1,1)&1,2,6&1,2,3,4,5
 \end{array}.
$$
For the four tests this yields
$$
 \frac{P_{R_0}^2}{W}=I^{b+2c},\qquad
 \frac{P_{R_1}}{P_{R_0}}=(-1)^c,\qquad
 \frac{P_{C_\pm}}{P_{R_0}}=W(C_\pm)m^{(1+b+c\bmod 2)}I^{1-2b}(-1)^{bc}.
$$
The four extensions at fixed $b,c$ have distinct $I$ since $1+\rho$ generates the first two principal-unit digits.

## 4. Consistency with the unequal tests

We check that the very same companions give the previously calculated unequal-level values. For $F=\sum d_j X^j=X^8+\sum_{i=1}^8 c_i X^{8-i}$ put
$$
 e_j=\overline{t^{-\lceil3j/4\rceil}d_j/d_0},\qquad
 h_j=\overline{t^{\lfloor3j/4\rfloor}c_j}.
$$
Write $Q_1=\theta(1+x)$ and $Q_3=\theta(1+t^{-2}B^{-3})$. Expansion of the displayed polynomials gives
$$
\begin{array}{c|c|c|c|c}
 r&(e_1,e_2,e_4,e_5)&(h_2,h_3,h_4)&Q_1&Q_3\\\hline
 1&(0,a,0,0)&(0,0,0)&(-1)^a&(-1)^a\\
 3&(0,a+b,0,0)&(b,0,0)&(-1)^a&(-1)^a\\
 5&(1+b,c,0,b)&(0,b,0)&I^{-2}(-1)^{bc}&I^{-2}(-1)^{b(1+c)}
\end{array}.
$$
For the last column use $t^{-2}B^{-3}=x/(1+a x+d)$. At $r=1,3$ the quotient of this principal unit by $1+x$ starts at degree four. Through degree six the only terms that can occur are multiples of $x^2,x^3,xd$. Each has trivial strict trace by the Newton identities above. At $r=5$ the multiplicative digits for the two units in the order $(b,c)=00,01,10,11$ are respectively
$$
 \{2\},\{2,4,6\},\{2,3,4\},\{2,3,5,6\}
 \quad\text{and}\quad
 \{2,3,4\},\{2,3,5\},\{2,4\},\{2,6\}.
$$
This proves the two unit columns without transferring an earlier choice of model. From [S6p-lower-matrix §§1–2](../S6p-lower-matrix.md) the quadratic bit is $e_1$ and the normalized cubic is $Q_3^{-1}v^{-(e_1+e_4\bmod2)}(-1)^{e_2+e_5+1}$. From [S6p-upper-matrix §1](../S6p-upper-matrix.md) the line value is $Q_1^{-1}(-1)^{h_2+h_3+h_4}$ with $B,C$ of [Scalar §3](Scalar.md) equal to $h_3,h_4$ respectively. These reproduce the unequal-level formulas with precisely the labels used in (8).

This proves the contact formulas from the full-line integral identities for the 28 families of self-twist order one. The variable reverse coefficient is computed directly in (7), including the sign at the fourth cut. The inputs outside this calculation are the local type and integral results of R, the indicated unequal-level integral reductions and the arithmetic comparison. No comparison in rank eight was used to evaluate (7) or (8).
