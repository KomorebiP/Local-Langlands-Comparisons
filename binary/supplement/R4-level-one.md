# All five level-one rank-two tests against shallow rank-four rows

The twenty comparisons split into twelve elliptic cases (§§1–4) and eight scalar-twist cases (§5). Each calculation is local and uses the large rank-four row only at depth zero or Swan one.

I work over any local field $F$ with residue field $\mathbf F_2$, uniformizer $t$ and additive character $\psi$ inducing the sign on the residue field and trivial on $tO$. In particular $\psi(2/t)$ need not be one. All centers are normalized at $t$. This calculation addresses **twelve** comparisons in [Standard §4](Standard.md). I take the three tame and one Swan-one inertial rows $\pi$ in rank four, and the three elliptic torsion-two inertial tests $S$ in rank two of Swan two. The result is
$$
 W(\pi\times S)=W(S)^4 .
$$
The ordinary conductor is 16. On the Weil side the two breaks are at most $1/4$ and exactly $1$, respectively. [Deligne–Henniart 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) gives this value directly by subtracting four trivial copies from the large row whose determinant is trivial. I assume that the rank-two partner is known with the same standard root and Swan, as in [Dyadic §4.1](Dyadic.md).

## 1. Models

Set
$$
 B=\begin{pmatrix}0&-1\\1&-1\end{pmatrix},\qquad
 J=t^\mathbf Z\langle B\rangle(1+tM_2(O)),\qquad D=\operatorname{diag}(-t,1).
$$
Here $B^3=I$ and its characteristic polynomial is irreducible modulo $t$. The character $\lambda$ of $J$ is trivial on $tI$ and has
$$
 \lambda(B)=\zeta,\quad \zeta^3=1,\qquad
 \lambda(1+tX)=\psi(\operatorname{tr}(BX)).
$$
The compact inductions are precisely the three elliptic tests. This is the minimal unramified quadratic index-one type, as in [Standard §2.1](Standard.md) with block size two and period one. The residue choices $B$ and $B^2$ are conjugate, and the scalar leading term gives the fourth torsion-two class separately. The center is allowed to be wild. In particular $\omega_S(-1)=\psi(2/t)$. The Godement–Jacquet test on $1+tM_2(O)$ with inverse character has Fourier support $(B/t)(1+tM_2(O))$, so the calculation of [Standard §2.1](Standard.md) gives
$$
 W(S)=\zeta^{-1}\psi(-1/t),\qquad W(S)^4=\zeta^2 .
$$

Use the inverse Whittaker character on the small entry. Write $J'=D^{-1}JD$ and $\lambda'(k)=\lambda(DkD^{-1})$. The small Whittaker function is supported on $U_2 J'$ with value $\psi(-x)\lambda'(k)$ at $n(x)k$, where $n(x)=I+xE_{12}$. Indeed $U_2\cap J'$ has $x\in O$ and the compact character there is $\psi(-x)$. Compact induction therefore supplies this function. On the large entry use the functions of [Wild-route §2](Wild-route.md). The center is trivial. Write $I^+_j$ for upper unitriangular reduction and $U_j$ for the upper unipotent group over $F$.

I use [Jacquet–Liu, Theorem 2.3](https://arxiv.org/pdf/1601.03656v3#page=7), with $j=0$, as in [Wild-route §3](Wild-route.md). The functional equation has the central sign $\omega_S(-1)^3$. Right translate the large function by
$$
 h=I-t^{-2}E_{13}+t^{-1}E_{23}.
$$
The denominator has arguments $\operatorname{diag}(g,I_2)h,g$. The dual arguments are
$$
 M=\begin{pmatrix}0&I_2\\ A&AY\end{pmatrix},\qquad A,\qquad
 Y_1=(-t^{-2},t^{-1})^t,
$$
where $Y_1$ is the first column and the second column of $Y$ is free. As usual the two Whittaker characters cancel in changing representatives of the smaller argument by $U_2$. For either integral, on a specified shell the smaller support permits integration over the compact part of $J'$ times the fixed central power of $t$. The quotient by the compact intersection with $U_2$ contributes a fixed positive volume.

## 2. Denominator

The translation contributes the shear $\psi(-g_{21}/t^2+g_{22}/t)$. For the large function the remaining argument has support exactly at $g\in U_2 I^+_2$. This follows from the fixed last row and block elimination in [Wild-route §3.1](Wild-route.md) for the affine model. In the tame model the fixed last row forces central shift zero. The last-row variant of the finite Bessel lemma (inverse-transpose and reversal) forces upper unitriangular reduction of the compact factor after eliminating the upper group. In particular $v(\det g)=0$. Thus take
$$
 g=D^{-1}jD,\qquad j=(I+tX)B^i,\qquad i=0,1,2 .
$$
The last row of $g$ is $(-t j_{21},j_{22})$. The support condition is exactly $j_{22}$ a unit, excluding $i=2$. Subtracting $g_{12}/g_{22}$ times the last row cancels the upper entry and leaves a lower triangular matrix with diagonal units and subdiagonal in $tO$. The large value before translation is $\psi(-j_{12}/(tj_{22}))$. Apart from $\zeta^i$ the total phase is therefore
$$
 \psi\left(\frac{-j_{12}/j_{22}+j_{21}+j_{22}}{t}+\operatorname{tr}(BX)\right).
$$
For $i=0$ this is identically $\psi(1/t)$ by reducing the numerator modulo $t^2$. For $i=1$ varying $\bar X_{11}$ adds a nonzero linear coefficient in the residue character, hence that integral is zero. Indeed $j_{12}$ varies by $-t$, $j_{22}$ is a unit and $\operatorname{tr}(BX)$ has no $X_{11}$ term. Haar measure here is constant times additive measure in $X$. Thus the denominator is nonzero, with phase $\psi(1/t)$.

## 3. Dual shell

By the unequal-level conductor formula the dual shell needed is $v(\det A)=16-8=8$, so use $A=t^4 k$, $k=D^{-1}jD$ and $j=(I+tX)B^i$ as above. Divide the large argument by $t^2$ and write
$$
 C=t^2M^{-1}=
 \begin{pmatrix} Z&t^{-2}k^{-1}\\ t^2 I_2&0\end{pmatrix},
 \qquad Z=-t^2 Y,\quad Z_1=(1,-t)^t .
$$
The large support is $C\in I_4^+ U_4$. For the tame model this uses the first-column lemma on the inverse compact term, since $C$ has first column reducing to $e_1$. Write $Z_2=(y,z)^t$. After the first pivot the next column starts with $(\delta,tr,t^2)^t$ where $\delta=z+t y$ and $r=-t y$. Thus $\delta\in O^\times$, $r\in O$. The change of variables has constant absolute Jacobian. After the second pivot the remaining block is
$$
 P=D^{-1}L D,\qquad
 L=\begin{pmatrix}a&b\\ c&d\end{pmatrix}
    =\begin{pmatrix}-1-r/\delta&r/\delta\\1/\delta&-1/\delta\end{pmatrix}j^{-1}.
$$
This follows by eliminating the first two columns of $C$ in order. Since $L\in\mathrm{GL}_2(O)$ and $P_{21}=-tc$, the remaining support condition is just $a\in O^\times$. In particular $P_{12}=-b/t$ may have a pole.

In the decomposition $C=L_4 U$ with lower triangular $L_4$ and upper unitriangular $U$, the three adjacent upper entries are $-r/t,c/t,-b/(ta)$. The inverse argument uses their negatives. The lower-triangular inverse has bottom-left entry in $t^2O$, since the first lower column has entries $1,-t,t^2,0$ and all strictly lower entries of the compact triangular factor lie in $tO$. Consequently the affine and tame rows have the same phase on this support. Including the small entry it equals
$$
 \zeta^i\psi\left(\frac{r-c+b/a}{t}+\operatorname{tr}(BX)\right).
$$

Fix the pivots and $i$. Put bars on $a,b,c,d$ for reduction modulo $t$. They are independent of $X$ and $\bar a=1$. Expanding $L$ by right multiplication by $I-tX$ modulo $t^2$ gives coefficients of $X_{11},X_{12},X_{21},X_{22}$ in the total residue character
$$
 \bar c+\bar b,\quad 0,\quad \bar d+\bar b+1,\quad \bar b+1 .
$$
The integral vanishes unless $\bar L=\bar B^2$. The left matrix in the formula for $L$ reduces to $\bigl(\begin{smallmatrix}1&0\\1&1\end{smallmatrix}\bigr)$ if $\bar r=0$ and $\bar B$ if $\bar r=1$. The only surviving case has $i=2$ and $\bar r=1$. There the whole $X$ dependence cancels. At $X=0$ one obtains $a=r/\delta,b=1,c=-1/\delta$, so
$$
 r-c+b/a=r+1/\delta+\delta/r\equiv 3\pmod{t^2}
$$
since $\delta,r$ are congruent to one modulo $t$. The surviving domain is open of positive measure. Its phase is $\zeta^2\psi(3/t)$.

Dividing by the denominator and the functional-equation central sign gives $\zeta^2\psi(2/t)/\omega_S(-1)^3=\zeta^2$, as required. The omitted real factors are positive, and the central gamma value has absolute value one by unitarity, duality and the unequal-rank functional equation. This recovers the complete factor since the Euler factors are one and the exponent is eight.

## 4. Independent finite check of the signs

I also ran a finite verification of the residue sums, using the displayed pre-expansion phases in §§2–3. Over each of $\mathbf Z/4$ and $\mathbf F_2[t]/t^2$ I encoded a digit pair $a_0+a_1t$ as $a_0+2a_1$. Multiplication is ordinary multiplication modulo four in both encodings. Addition is ordinary modulo four in the first and bitwise exclusive-or in the second. The two rings cover all binary possibilities at length two, since either $v_F(2)=1$ or $2=0\bmod t^2$.

For each $i$ I ran through the sixteen binary $X$ in the denominator and all sixteen $X$ times the four $r$ and two unit $\delta$ in the numerator. For every supported term I stored the encoded digit of the additive phase argument after multiplication by $t$. Taking the count at code 1 minus the count at code 3 (the latter contributes the opposite sign), the denominator totals by $i$ were $(16,0,0)$ in both rings. The numerator totals were $(0,0,-64)$ in $\mathbf Z/4$ and $(0,0,64)$ in the other ring. The code 0 and 2 counts cancel in every case. The relative minus in the first ring is exactly the functional equation sign. These finite counts are checks on the residue sum only.

## 5. The two scalar twists as small rows

The remaining two rank-two orbits of Swan two are $S=S_0\chi$ with $S_0$ the tame rank-two row or a representative of the rank-two Swan-one orbit. Here $\chi$ is the unique normalized character with $\chi(1+tx)=\psi(x)$, trivial on $1+t^2O$ and $t$. It is quadratic. The two twists have Swan two by unequal levels and are distinguished by their torsion numbers. Their centers are trivial, unlike the elliptic tests. These exhaust the remaining rows by [Standard §4](Standard.md). In both cases $W(S)^4=1$ by [Character twists (1)](Character-twists.md) since $W(\chi)^2=\chi(-1)$. Deligne–Henniart 4.6 again gives the required value one on the Weil side for every large row in this note.

For the matrix calculation replace the smaller Whittaker function and larger translation by
$$
 W'_S(g)=\chi(\det g)\, W'_{S_0}(g\Delta),\quad
 \Delta=I_2-t^{-1}E_{12},\quad
 h=I_4-t^{-2}E_{13}.
$$
Here $W'_{S_0}$ uses the inverse Whittaker character and is the tame or affine function of [Wild-route §2](Wild-route.md). Its values on lower triangular elements of $I^+_2$ with subdiagonal entry $c$ are $\psi(-e c/t)$, where $e=0$ for the tame and $e=1$ for the affine row. Signs of residue arguments are immaterial. All central signs in the functional equation are now one.

### 5.1. Direct integral

The larger support allows lower triangular representatives
$$
 g=\begin{pmatrix}u&0\\ c&v\end{pmatrix},\qquad u,v\in O^\times,\quad c\in tO.
$$
The shear contributes $\psi(-c/t^2)$. The last row of $g\Delta$ is $(c,v-c/t)$, so at determinant valuation zero the smaller support requires $c\in t^2O$. This condition suffices by upper elimination and the description on $I^+_2$. The total phase is
$$
 \chi(uv)\psi\left(\frac{u}{t(v-c/t)}-\frac{c}{t^2}\right)=\psi(1/t).
$$
To see this set $u=1+tu'$, $v=1+tv'$ and $c=t^2 c'$, and reduce the numerator of the first fraction modulo $t^2$. Thus the direct integral is nonzero.

### 5.2. Dual integral

The same shell has $A=t^4 g\Delta^{-1}$ modulo left upper operations, where initially $g$ belongs to $\mathrm{GL}_2(O)$ for the tame row and to $I_2^+$ for the affine row. In the matrix $C$ of §3 replace $k$ by $g\Delta^{-1}$ and put $Z_1=e_1$. With $Z_2=(-r,\delta)^t$ the first elimination gives the pivot vector $(\delta,t^2 r,t^2)^t$. Thus $\delta$ is a unit and $r\in t^{-1}O$ since the second entry must be in $tO$. The next elimination gives the block
$$
 P=\begin{pmatrix}-1&-r/\delta\\0&-1/\delta\end{pmatrix}\Delta g^{-1}
   =\begin{pmatrix}-1&H\\0&-1/\delta\end{pmatrix}g^{-1},
 \qquad H=t^{-1}-r/\delta .
$$
Here $H\in t^{-1}O$ and is a free variable with unchanged absolute Jacobian. The condition $P_{21}\in tO$ implies $g\in I^+_2$, so use the same lower triangular representatives $u,v,c$ as in §5.1. The quotient measure is constant times additive measure on these variables, since upper elimination divides by a unit. The last support condition is
$$
 P_{11}=-(v+Hc)/(uv)\in O^\times,\quad\text{equivalently }Hc\in tO,
$$
by binarity. The other entries used below are $P_{21}=c/(uv\delta)$ and $P_{12}=H/v$.

The adjacent entries of the upper elimination factor are $-r,-P_{21}/t^2,P_{12}/P_{11}$. The large affine term is again trivial as in §3. Including the small function the phase is therefore
$$
 \chi(uv)\psi\left(
 \frac{\delta}{t}+ H\left(\frac{u}{v+Hc}-\delta\right)
 +\frac{c}{uv\delta t^2}-\frac{ec}{t}
 \right).
$$
When $H\in O$ the substitution $c\mapsto c+t^2$ preserves the domain and multiplies the integrand by $-1$. Indeed the term with denominator $t^2$ changes by a unit, and the other changes belong to $tO$. This part vanishes. Otherwise $H=H_0/t$ with $H_0$ a unit and $c=t^2 c'$ by support. Write $\delta=1+t\delta'$. Modulo $tO$ the $\psi$ argument is
$$
 1/t+\delta'+(u'-v'-c'-\delta')+c'=1/t+u'-v'.
$$
Multiplying by $\chi(uv)$ leaves precisely $\psi(1/t)$. This surviving domain has positive measure. Dividing by the direct integral gives central phase one. The same unitarity argument gives the asserted value, completing another eight pair checks. Thus all twenty comparisons of the **old** rank-four rows with the new rank-two tests in [Standard §4](Standard.md) hold by these calculations.

I checked these last expressions with the same two residue rings as in §4. Enumerating $u,v,\delta$ among the two unit codes, and $tH,c/t$ among all four codes, gave 96 supported tuples for each ring and each $e$. The integral-$H$ part gave sixteen occurrences of each phase code and the other part gave 32 occurrences of code 1. All supported direct phases gave code 1.
