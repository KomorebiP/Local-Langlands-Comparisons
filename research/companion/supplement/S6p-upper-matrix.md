# Swan six, the matrix tests above level three quarters

30 December 2026 · Calculation for review

Let $F$ have residue field $\mathbf F_2$, in either characteristic. Take a prime $t$ and an additive character $\psi$ of conductor ideal $\mathfrak p_F$. I use the 98 centered inertial families of [S6-top-matrix](S6-top-matrix.md), with $I=W(\Pi)^4$ as in [S6-one-standard](S6-one-standard.md) and [S6-standard](S6-standard.md). For a supercuspidal test $L$ of rank $m\le4$, Swan $w$ and level $y=w/m>3/4$, set
$$
 \mathcal R_\Pi(L)=\frac{W(\Pi\times L)}{W(L)^8}.
$$
The Euler factors are one and the pair Swan is $8w$ by unequal levels. The ordinary conductor is $8m+8w$. Hence the quotient is unchanged by unramified shifts of $L$ and by centered shifts of $\Pi$. I work with unitary representatives.

**Above one the quotient is always one.** This includes $5/4,4/3,3/2$ and all higher levels. The sole other possibility is $y=1$.

At level one let $D$ be the companion of the **dual** test in the powers frame of [Separated §2](Separated.md). On grades let $z_1,\ldots,z_m$ be the eigenvalues of $D^{-1}/t$ in the algebraic residue field, counted with multiplicity. Put
$$
 R=\sum z_i,\qquad E_2=\sum_{i<j}z_i z_j,\qquad P_3=\sum z_i^3 .
$$
These three elements are binary. Equivalently reduce the coefficients of the inverse characteristic polynomial and take its third power sum. For the arithmetic test labels they are the symmetric functions of the inverse leading digits, by [S4-four §3](S4-four.md) and the same scalar twist rule used in [S5-unit §§8–9](S5-unit.md). More explicitly, over the unramified field of inertia-orbit degree $f$, remove the last scalar by a line of digit $d$. Each conjugate of $d^{-1}$ occurs $m/f$ times. At $m/f=3$ all digits are one. For clarity, the case $m=4,f=2$ only needs a binary versus nonbinary distinction in the residue field of order four. The binary case is characterized on either side by a drop in level upon twisting by the binary line of break one. On the matrix side this follows by subtracting the leading scalar, and on the parameter side by cancellation on the last group. The rank-four comparison preserves this drop by its line-twist conductor identities. This description of the test digits serves only to interpret the matrix formulas.

## 1. One formula for both torsion numbers

Let $B$ be the actual field parameter acting in rank eight with repetitions, $\theta$ the simple character and
$$
 P_B(Z)=Z^8+\sum_{j=1}^8 c_j Z^{8-j},\qquad
 h_j=\overline{t^{\lfloor3j/4\rfloor}c_j},\qquad
 Q=\theta(1+tB).
$$
The last value is defined on field principal units, with the transferred character at multiplicity two. I obtain
$$
 Q^2=(-1)^{h_3},\qquad
 \mathcal R_\Pi(L)=
 Q^{-R}(-1)^{(h_2+h_3)R+h_3 E_2+h_4 P_3}
 \qquad(y=1).                                                     \tag{1}
$$
Read $R$ in the first factor as zero or one. The $E_2$ term is necessary even when $R=0$. For instance on two copies of the binary digit the quotient is $(-1)^{h_3}$.

### 1.1. The integral comparison

Use [Ueda R (7.4), (7.9), (7.12)–(7.13), pp. 39–42](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=39) and [Proposition 18.18(i)–(ii) and its proof, Steps 4–5, pp. 125–129](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=125) as in [Separated §§2–4](Separated.md). I compare the two local evaluations separately, with $\Pi$ in the first slot and with a depth-zero reference of trivial center in its place. The latter gives $W(L)^8$ by tame replacement. Proposition 18.18(iii) on two members of one class would not by itself compare these first slots.

Write $A$ for the companion of $P_B$, so that for a repeated parameter $A$ includes its nilpotent part. In the reference slot use the nilpotent companion $N$ of $Z^8$. Write $P_D(Z)=\sum_{i=0}^m d_iZ^i$ including any multiplicities. We have
$$
 v_F(c_j)\ge-\lfloor3j/4\rfloor,\qquad
 v_F(d_i/d_0)\ge\lceil iy\rceil,\qquad v_F(d_0)=-w.
$$
At the scalar meeting cut $y$ the two first graded polynomials are both $Z^8$, coprime to the test relation. On powers bases of weights $-iy$, the last-column difference $A-N$ has nonnegative shift by
$$
 (j-1)y-\lfloor3j/4\rfloor\ge0\quad(1\le j\le8).
$$
Thus the first Whittaker rows agree throughout the terminal weak group. Indeed the upper factor in triangle elimination gives the same Whittaker character. The lower increment stays weak at each cut down to $3/4$ and is strict there. Transport by R (7.4) gives identical strict evaluations since the last-column difference pairs trivially with the increment at $y$. In the reverse integral the graph on the numbered powers vectors is unchanged. Its extra phase also pairs $A-N$ with an increment of positive shift. This retains all weak digits, including at the nonintegral test levels. The rectangular volumes, support and central sign are common.

The remaining forward translation after removing $d_0$ is $P_D(A)/d_0$. It acts inversely. This is a norm unit at the meeting cut by the nilpotent first graded variable. As in R 18.18, Step 4, it stays a norm translation back to the initial cut, commutes with the projectors and therefore has its initial evaluation. In particular the value on the inducing space is read on
$$
 T=P_D(B)/d_0=1+\sum_{i=1}^m(d_i/d_0)B^i .
$$
In the repeated case this last passage is precisely the reduction of a polynomial translation to its diagonal evaluation by R 18.18(ii). The residual factor acts trivially on principal units and the diagonal simple character is the product on the two copies. One must keep $A$ as the full companion in the graph argument above. On the nilpotent reference the translation is trivial by transport to a sufficiently small positive cut. The removed scalar acts trivially by centering.

In the reverse evaluation the changed translation is $C=P_B(D)D^{-8}$. Its increment has shift at least $\min_j(jy-\lfloor3j/4\rfloor)\ge y$. It acts through the strict character, which is unchanged on moving the translation through any weak factor. Terms of order two in the inverse are invisible. The inverse translation in the denominator therefore gives the direct sign of
$$
 \sum_{j=1}^8 c_j\operatorname{tr}(D^{1-j}).
$$
The $j=1$ term cancels the monic frame sign $\psi(m c_1)$. For $j>1$ the other terms have positive shift when $y>1$. At $y=1$ only $j=2,3,4$ need be kept. Their sign is
$$
 (-1)^{h_2 R+h_3 R+h_4 P_3},
$$
since $\sum z_i^2=R^2=R$.

### 1.2. The field translation

For $y>1$ each term of $T-1$ has shift at least $i+1-3i/4>3/4$, proving the assertion at these levels. For $y=1$ factor out $(1+tB)^R$. The remaining increment has shift at least $1/2$, strictly above the simple character cut $3/8$. Its contribution through shift $3/4$ is
$$
 E_2\, t^2B^2+(E_3+R E_2)t^3B^3,
$$
where $E_3$ is the elementary third sum, zero when $m<3$. Indeed modulo the next coefficient digits the polynomial of $T$ is the product of the factors $1-z_i tB$. Lifting the binary signs arbitrarily in this display is harmless by the positive extra shift of any error. The two strict trace residues are
$$
 \overline{t^2\operatorname{tr}(B^3)}=h_3,\qquad
 \overline{t^3\operatorname{tr}(B^4)}=0.
$$
These follow from Newton's identities and the coefficient bounds. For the cube only $-3c_3$ can contribute, and for the fourth power only $-4c_4$ could contribute, with even multiplicity. Also $(1+tB)^2=1+t^2B^2$ modulo shifts above $3/4$. Thus the forward contribution is $Q^{-R}(-1)^{h_3 E_2}$, and $Q^2=(-1)^{h_3}$. This proves (1).

## 2. The 28 torsion-one families

Use the complete-chain notation and the bits $r,a,b,c$ of [S6-models §1](S6-models.md). With $I$ from [S6-one-standard](S6-one-standard.md), the complete list is
$$
\begin{array}{c|c|c|c|c}
 r&\#&(h_2,h_3,h_4)&Q&\mathcal R_\Pi(L)\text{ at }y=1\\ \hline
 1&4&(0,0,0)&(-1)^a&(-1)^{aR}\\
 3&8&(b,0,0)&(-1)^a&(-1)^{(a+b)R}\\
 5&16&(0,b,0)&I^{-2}(-1)^{bc}&I^{2R}(-1)^{b((1+c)R+E_2)}
\end{array}                                                       \tag{2}
$$

Here $B=\beta$ in the notation of those models. The leading degree $-6$ action gives two binary cycles of length four, hence $h_4=0$. To read $h_2$ form two-cycles of total shift $-8$. There are no diagonal entries. Only $(-6,-2)$ at $r=3$ contributes, with multiplicity $b$. The possible $(-4,-4)$ and $(-5,-3)$ pairs have disjoint source and return masks. For $h_3$ use the cubic trace of §1.2, so the total shift is $-16$. The three placements of a degree $-4$ mask contribute its parity. Two degree $-5$ masks have zero product even after cyclic rotation of the word. This gives precisely $b$ at $r=5$, zero otherwise.

For $r=1,3$ put $B=\gamma_a+Z$. The unit $1+t\gamma_a$ belongs to the predecessor centralizer, with increment of shift two on the complete chain. Its predecessor action is the square of the binary quartic unit value, $(-1)^a$ by [S6-top-matrix §2](S6-top-matrix.md). The perturbation sign is the residue of $\operatorname{tr}(Zt\gamma_a)$. On dividing $1+tB$ by $1+t\gamma_a$ the remaining increment has shift at least $8-r\ge5$, hence is strict. Its trace sign reads $\operatorname{tr}(BtZ)$, since further factors have positive total shift against $B$. The two signs cancel by cyclicity and the positive shift of $tZ^2$.

For $r=5$ put $\Delta=t^3B^4-1$ as in S6-one-standard §3. Then
$$
 \frac{1+tB}{(1+\Delta)^2}=1+X,\qquad
 X=(1+\Delta)^{-2}(tB-2\Delta-\Delta^2).
$$
The leading symbols of $tB$ and $\Delta^2$ coincide, so $X$ has shift at least three. Its third symbol is parity-constant since $X$ belongs to the octic field. Thus [S6-one-standard §2](S6-one-standard.md) gives the strict trace expression for the action even when this symbol is nonzero. Here is the small calculation. Use source masks in decimal with bit $i$ on source $i$. Through degree six put $Y=tB+\Delta^2$ and use $X=Y+\Delta^2 Y$ in characteristic two. The relevant shifts stay within a window of length less than eight, so the same residue calculation works in mixed characteristic.
$$
\begin{array}{cc|rrrr|c}
 b&c&X_3&X_4&X_5&X_6&\overline{\operatorname{tr}(BX)}\\ \hline
 0&0&0&0&0&0&0\\
 0&1&0&255&195&255&0\\
 1&0&255&214&60&8&0\\
 1&1&255&41&170&117&1
\end{array}
$$
For instance the product of degree $j,k$ masks $x,y$ has source digits $x_{i+k}y_i$ in degree $j+k$, and the trace reads degree zero. Since $\theta(1+\Delta)=I^{-1}$, this gives $Q$ as stated. The [independent rational-matrix check](S6p_upper_matrix.py) verifies the three characteristic digits and the unit corrections at $t=2$.

## 3. The 70 torsion-two families

Use $E/F$ unramified quadratic, $k=\mathbf F_4$, and let $\operatorname{Tr}$ denote the absolute residue trace. As in [S6-standard §2](S6-standard.md), write
$$
 u^4=t(1+[a]u+u^3),\quad B_0=[c]u^{-3},\quad
 a\in k,\quad c\in k^\times,\quad H=1+[a]u+u^3.
$$
Here $[\,]$ denotes the multiplicative lift. For full-degree types use the lifted simple character $\theta_0$ over $E$. For the four repeated types take the binary quartic model twice, with $c=1$ and $a=0,1$. The resulting rule for use in (1) is
$$
 h_2=\operatorname{Tr}(c a),\qquad h_3=\operatorname{Tr}(a),
 \qquad h_4=\operatorname{Tr}(c),\qquad
 Q=\theta_0(1+[c]u/H)                                             \tag{3}
$$
for full degree. For repeated types take all $h_j=0$ and $Q=(-1)^a$.

In the notation $\ell(x)=\theta_0(1+[x]u)$ of [S6p-lower-matrix §1](S6p-lower-matrix.md), formula (1) therefore simplifies to
$$
 \mathcal R_\Pi(L)
 =\ell(c)^{-R}
 (-1)^{\operatorname{Tr}(a)(R+E_2)+\operatorname{Tr}(c)P_3}.        \tag{4}
$$
Indeed $(1+[c]u/H)/(1+[c]u)$ has second digit $ca$, with third digits invisible. Its strict sign is the absolute sign of $c^2a^2$, giving $Q=\ell(c)(-1)^{h_2}$. In the repeated case read $\ell(1)$ as the square of the binary value. This gives (4) there too.

### 3.1. The change of parameter

The parameter in the original rank-eight field need only agree with the convenient model on the strict cut. Individual $Q,h_2$ can then depend on the representative. I check the combined factor in (1).

Make the interior identification of S6-standard §2, so the $E$-linear difference $V=B-B_0$ has shift at least $-1/4$ on the common chain, and the interior characters are identified by conjugacy. Thus $1+tB_0$ acts on the initial simple-character space by $\theta_0(1+tB_0)$, using interior restriction. The same statement in multiplicity two uses the two diagonal copies. The quotient of $1+tB$ by $1+tB_0$ has increment $tV$ modulo shifts strictly above $3/4$. It therefore changes the forward value by the sign of $\operatorname{tr}(tB_0 V)$. For $h_2$ the identity
$$
 c_2(B)-c_2(B_0)=\operatorname{tr}(B_0)\operatorname{tr}(V)
                  -\operatorname{tr}(B_0V)+c_2(V)
$$
gives the identical change of sign after multiplication by $t$, since the other terms on the right are integral. The signs cancel with the common multiplicity $R$. The coefficient bounds for $h_3,h_4$ improve beyond the required digits for any term involving $V$ by the extra shift $1/2$. This proves the claimed invariance and permits the use of $B_0$.

### 3.2. Reading the labels

For the reciprocal quartic $Z^4+[a]Z^3+Z-t^{-1}$ let $s_j$ be the power sums. The coefficient of $t^{-1}$ in $s_6$ is $6[a]^2$ and that of $t^{-2}$ in $s_9$ is $-9[a]$. These follow by Newton's recursion over the integers. Thus the second coefficient for $B_0$ over $E$ is $[c]^2(s_3^2-s_6)/2$ with $t^{-1}$ digit reducing to $c^2a^2$. This identity is computed integrally before specialization. On adding the conjugate block the cross term is integral. The absolute trace of $c^2a^2$ is that of $ca$. For $h_3$ the cube trace uses $[c]^3s_9$, giving the trace of $a$. The fourth coefficient is the sum of the two leading quartic coefficients, giving $\operatorname{Tr}(c^4)=\operatorname{Tr}(c)$. For two identical binary copies these three sums all vanish in residue characteristic two. The repeated unit character squares the binary quartic value, which gives $(-1)^a$ by S6-top-matrix §2.

Here is how (3) relates to the standard invariant. In the full-degree case write $\rho$ for the action of $[c]^{-4}$, so $I=\rho\theta_0(H)^3$. Here $\rho=1$ when $c=1$. When $c\ne1$ each of the three residue choices gives one of the three cube roots. The following table takes one member of each Frobenius orbit of parameters, and for binary parameters only the exchanged characters. Each independent sign is equally frequent at fixed $I$, and at fixed $\rho$ when applicable.

| Matrix data | Count | $Q$ |
|---|---:|---|
| Repeated, $a=0,1$ | 4 | $(-1)^a$ |
| $c=1,\ a=0$ exchanged | 3 | $-1$ |
| $c=1,\ a=1$ exchanged | 3 | $1$ |
| $c=1,\ a\notin\mathbf F_2$ | 12 | $\pm i$ independently |
| $c\ne1,\ a=0$ | 12 | $\pm1$ independently |
| $c\ne1,\ a=1$ | 12 | $\pm1$ independently |
| $c\ne1,\ a=c$ | 12 | $I/\rho$ |
| $c\ne1,\ a=c^2$ | 12 | $\pm i$ independently |

Indeed the four choices of $\theta_0$ differ by all additive characters of the first digit. The relevant two first digits are $c$ for $Q$ and $a$ for $\theta_0(H)$. Distinct nonzero digits therefore vary independently. At $a=0$ the second digit and all higher ones are prescribed, and only the value with first digit $c$ varies. Its square is determined by (1). When $a=c$, the numerator $H+[c]u$ in the unit for $Q$ acts trivially by the strict trace at the third digit, since $2[c]u$ has shift above three quartic digits. Thus $Q=\theta_0(H)^{-1}=\theta_0(H)^3$.

For binary parameters with $c=1$, write $\omega^2+\omega=1$ in $k$. Frobenius exchanges the two first-digit generators $1+[\omega]u,1+[\omega^2]u$, whose values have the same square. The values are opposite for the nonfixed characters. Multiplying the former generator by $1+u$ gives the latter times a unit with second digit $\omega$. Its sign is $(-1)^a$ by the strict trace, and third digits act trivially. Hence $\theta_0(1+u)=-(-1)^a$ in the exchanged cases. At $a=0$ this is $Q$ directly. At $a=1$ it is also $Q$, since $Q=\theta_0(H)^{-1}$ and $H/(1+u)$ starts at the third digit.

In particular at torsion one and $r=5$ the line of break one detects $c$ when $b=1$ in (2). The two lower cubic tests in S6p-lower-matrix detect it when $b=0$. These complementary tests separate all sixteen such families together with $I$, since each fixed $b,c$ has four different $I$ values. Equations (1)–(4) are matrix-side predictions. Assigning the arithmetic families requires simultaneous agreement with the other test levels and the centered lift choices.
