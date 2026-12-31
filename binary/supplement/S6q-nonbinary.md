# The twelve families of constant pair Swan 22

30 December 2026 · Split calculation for review

These are the full-degree torsion-two rows with first label $c=1$ and **second** label $a\in k\setminus\mathbf F_2$, $k=\mathbf F_4$. They are the twelve monomial rows with $j=h=a$ in [S6p-upper-two](S6p-upper-two.md). I use $F,E,t$ and the characters of [S6q-matrix](S6q-matrix.md), in either characteristic. Write $W=W(\Pi)$ for the centered rank-eight standard root. The ordinary test is $Y$, with dual label $b\in\{0,1\}$, first unit $m$ as in S6q-matrix (1). Put $P=W(\Pi\times Y)$.

### Correction to the residue prescription

In [S6p-upper-two §1](S6p-upper-two.md) the phrase prescribing the actual residue action as a scalar character on **every** full-degree type is too strong. On the twelve types here that action is two-dimensional. The correction is to prescribe the scalar **twist** $\tau$ of the determinant-one implementation of residue multiplication on the Heisenberg space. Thus a primitive residue lift has trace $-\tau$ evaluated there, as proved below. Use for $\tau$ the arithmetic residue character. The standard calculation here uses only $c=1$, and the unequal-level comparisons at $c=1$ are independent of this choice. This correction therefore preserves the preceding partition and fixes the choice inside its four triples at pair Swan 22. At $c\ne1$ the original scalar rule still applies.

## 1. The common frame

Use the quartic field models with $B=u^{-3}$, $D=w^{-3}$,
$$
 u^4=t(1+[a]u+u^3),\qquad w^4=t(1+bw+w^3).
$$
Write $P_a$ for the quartic polynomial of $B$ over $E$, $P_b$ for that of $D$ over $F$. The full polynomial of $B$ is $P_a P_{a^2}$. Indeed the coefficient at $Z$ has nonbinary leading unit $a$, so it generates the residue extension. Write $A=a+b$, $Z_0=A^2$. In degree-zero matrices choose the basis $1,[A]$ of $E/F$. Use the letter $A$ also for the reduction of multiplication by $[A]$, and similarly for $Z_0$. In this basis
$$
 A=\begin{pmatrix}0&1\\1&1\end{pmatrix},\qquad Z_0=I+A .
$$
Use $X=E(u)$, $Y_0=F(w)$, with the common identification of $1,w^{-3},w^{-6},w^{-9}$ with $1,B,B^2,B^3$ and a second copy multiplied by $[A]$ on $X$. Denote the repeated $D$ again by $D$. Degrees in what follows are **quarter steps**, so $t$ has degree four, $D,B$ degree $-3$. Let
$$
 U=B-D,\qquad p=tD,\qquad
 d(M)=\overline{\operatorname{tr}_F(t D U M)},\qquad
 q(M)=\overline{\operatorname{tr}_F(t^2 D^2 U M)} .
$$
Here $M$ is a constant two by two matrix. The operator $U$ has just a last column over $E$ and degree at least $-2$. Both residues are defined, by rounding the shift $-1$ up to zero in ground valuation for the first. They depend only on the residue matrix. Directly,
$$
 q(M)=\operatorname{tr}_2(A M),\qquad
 d(I)=d(E_{12}),\qquad
 \overline{t\operatorname{tr}_F(U^2 M)}=0 .                         \tag{1}
$$
For $q$ take the partial trace first in the four coordinates. After scaling by $t^2$ only the $Z$ coefficient difference survives in the last coordinate of $D^2 U$, giving $a+b$ by S6q-matrix §3. The partial trace for $d$ is multiplication by some element of $k$, and $\operatorname{tr}_2(C)=\operatorname{tr}_2(CE_{12})$ on $k$ in this basis. In fact $d(M)=\operatorname{tr}_2(Z_0M)$, since the last diagonal entry of $DU$ is the negative difference of the second coefficients up to an integral multiple of the difference of the first. On multiplying by $t$ the residue is $a^2+b=Z_0$. For the last identity the partial trace of the square of the rank-one $E$-linear last column is the square of its integral trace. We will also use $\overline{t^2\operatorname{tr}_4(D^3)}=b$ and $\overline{t^3\operatorname{tr}_4(D^4)}=0$ by Newton's formulas.

At the common approximation $D$ the new irreducible graded relation is the quadratic with roots $A,A^2$, whereas the test has zero displacement. The cut is $1/2$ by [S6-top-matrix §3](S6-top-matrix.md). To see that the model is an actual full parameter here, $P_a-P_b$ has value of valuation $-11/4$ on $D$, with leading coefficient $A$ relative to $t^{-2}D$. Apply [Ueda R, Proposition 6.14](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=34) to this unramified perturbation, with the further perturbation zero. Alternatively the two leading digits give the simple stratum by the corresponding single change of approximation. The interior simple character with prescribed first unit $\ell(x)=\theta(1+[x]u)$ is available by restriction and descent as in S6p-upper-two §1. More explicitly the simple character group is the product of the field principal units and the degree-two group. The prescribed interior character agrees on their intersection with the strict trace by transitivity of trace. It extends across the product since the field units centralize $B$ and normalize the strict lattice. The final field centralizer has rank one.

For [R (7.11)–(7.13)](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=41) the map $L'$ reduces powers of $B$ modulo $P_b$. Its symbol in these coordinates is the first projection $L_0=(1,0)$. Indeed it is the identity on the first powers block and kills $P_b(B)$ times that block. Multiplication by $T=P_b(B)$ has symbol $A t^{-2}D$ between the two blocks. Consequently these latter vectors span the second block on grades. The filtration is split on both descriptions since the two leading residue basis elements are independent. Thus $L'-L_0$ has degree at least one. The leading transition $[A]t^{-2}D$ commutes with $D$ on grades and shifts by $-11$. Consequently the repeated coordinates give the same degree-one centralizer symbols and the same full strict lattice of degree at least two as the powers description.

## 2. The two-dimensional space

By the minimal predecessor and the cut $1/2$, the weak increments are $pM$ modulo degree two, and the strict ones are all increments of degree at least two. This applies also to columns for the weak rectangle. It follows from [R §§7.1–7.3](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=35) or the defining recursion. On the first space the strict action is $\psi(\operatorname{tr}_F(B\,\cdot\,))$ on increments. The commutator form on the weak symbols is
$$
 (M,N)\longmapsto\operatorname{tr}_2(A[M,N]).
$$
Indeed the $D$ contribution is a trace of a commutator of constant matrices, and the terms of degree three in the group commutator have zero trace against $D$ by (1)'s fourth-power identity. The radical is the centralizer $k$ of $A$. The full simple character group adds the field-unit symbols $k$ to the strict group. Its Heisenberg representation has dimension two, by the quotient of order four and the nondegenerate commutator. The same space is used at the cut since this is the first change from the full line. Principal units of $E(u)$ act by the prescribed character.

Let $\Lambda$ denote the action. Multiplication by $[A]$ permutes the three nonzero classes modulo the radical cyclically, since conjugation acts with order three and is nontrivial. The implementing matrix has order three and is nonscalar. There is a unique scalar twist with determinant one since squaring permutes cubic roots. In it the eigenvalues are the two primitive cube roots. Write $\Lambda([A])=\tau(A) C$ with $\det C=1$, $\operatorname{tr} C=-1$. The three possible residue extensions give exactly the three choices of $\tau$.

Write $E_0=E_{12}$ and set
$$
 K_0=(-1)^{d(E_0)}\Lambda(1+pE_0),\qquad K_j=C^j K_0 C^{-j}\quad (j=1,2).
$$
The marked Whittaker row is a left eigenvector of $K_0$ of eigenvalue one. Indeed the upper shear maps the second block into the first and kills the first, so is upper unitriangular also in the ordered full powers flag. Its Whittaker value is the indicated trace sign. Each $K_j$ is an involution, and they anticommute in pairs by (1). Take the initial vector on the positive eigenspace of $K_0$ with row value one. This determines all normalized evaluations as traces against $(1+K_0)/2$.

For clarity the matrix coefficient of $C^{-1}$ on that vector is
$$
 \frac{-1+(-1)^b\ell(1)}2 .                                        \tag{2}
$$
Here is the sign computation. Put $E_j=A^jE_0 A^{-j}$ on residues. The sum of the three is $I$ and the sum of the ordered products $E_iE_j$ for $i<j$ is $A$. Compare the product of the three shears with $1+tB$ on the strict group. Through degree three the difference is $-tU+p^2 A+p^3 E_0E_1E_2$, with lifts understood. Multiplying by the inverse of $1+tB$ adds the degree-three terms from $-p$ against the degree-two difference. Pairing with $B$ gives
$$
 d(I)+b\operatorname{tr}_2(A)+q(A)+q(I)=d(I)+b .
$$
The cubic powers of $p$ pair trivially by the fourth-power trace. Any change of a residue sign or of a constant lift adds four steps in mixed characteristic. The three prefactors of $K_j$ cancel $d(I)$ by (1), and $\theta(1+tB)=\ell(1)\Psi(a^2)=-\ell(1)$, where $\Psi$ is the absolute residue sign. Thus $K_0K_1K_2=(-1)^{b+1}\ell(1)$. The nonscalar matrix $C^{-1}K_0$ has determinant $-1$ and cube $K_2K_1K_0=-K_0K_1K_2$. Its trace equals that scalar cube by Cayley–Hamilton. Taking the trace against the positive projection gives (2).

## 3. The reverse integral

Use (7.13) of R. After the field translation in the test slot is removed the varying factor is
$$
 \psi(-\operatorname{tr}((L'B-DL')v))\,
 \Lambda(1+vL')\,\theta_D(1+L'v)^{-1}
$$
evaluated by the marked row and vector. The strict rectangle cancels pointwise. To see this, change $v$ by a strict column $z$ and compare the strict characters. Their linear terms cancel the graph. In the next terms the two degree-one symbols of $v$ and $L'v$ commute with the common leading multiplication in the rectangular sense, so the two traces cancel by cyclicity. All further terms have positive degree after pairing. One can also replace $L'$ by $L_0$ here. In fact for a change $\delta L$ of degree at least one the two new increments $v\delta L,\delta L v$ are strict. The graph cancels their linear terms, and the only next terms are the traces of $DvL_0v\delta L$ and $DL_0v\delta L v$ with opposite signs. They cancel on grades for the same reason.

Thus $v=p x$ for the four binary columns $x$. Let $M=xL_0$. The coefficient on the marked vector vanishes unless $\operatorname{tr}_2(A[E_0,M])=x_1+x_2=0$, by anticommutation with $K_0$. The zero column contributes one. The other surviving column is $(1,1)^t$, giving $M=Z_0+E_0$, $L_0v=p$. To calculate its action compare $1+p M$ with
$$
 (1+[Z_0]tB)(1+p E_0).
$$
The latter differs from the former through degree three by
$$
 [Z_0]tU+[Z_0]p^2 E_0+[Z_0]tU p E_0 .
$$
In the strict quotient the inverse of the former adds the product of the first two terms with $-pM$. The trace against $B$ gives the residue
$$
 d(Z_0)+q(M Z_0)+ b\operatorname{tr}_2(Z_0 E_0)
       +q(Z_0 E_0)+q(E_0 Z_0)=d(Z_0)+1+b .
$$
Here $AZ_0=I$ and $Z_0$ commutes with $A$. The graph and upper shear contribute $d(M)+d(E_0)=d(Z_0)$. Finally $\theta_D(1+p)^{-1}=m$ and the first field action is $\ell(Z_0)\Psi(a^2 Z_0)$ by the second digit of $tB$. Hence the reverse integral after the fixed factors has phase that of $1+\gamma$, with
$$
 \gamma=(-1)^{1+b}m\ell(Z_0)\Psi(a^2 Z_0).
$$
Its square as a unit $\gamma$ is $-1$ since $m^2=(-1)^b$ and $\ell(Z_0)^2=\Psi(aA)=(-1)^{1+b}$.

## 4. The field translations

Let $S=P_a(D)P_{a^2}(D)$. To compute $T=P_b(B)$ subtract $P_a(B)=0$. The constant terms agree since the norm of the quartic prime is $-t$. In addition to S6q-matrix §3 the subleading coefficient has residue $1+a^3$ for $B$, $1+b$ for $D$, from the third power sum of the reciprocal polynomial. Consequently
$$
 \frac{t^2 T}{[A]B}\equiv
 1+[A]tB+\left[(1+b)/A\right]\,(tB)^2\pmod{u^3}.
$$
The forward unit character is thus $\ell(A)\Psi(a^2 A+a(1+b)/A)$. The inverse $B$ action equals $W$ by [S6-standard §1](S6-standard.md), since its trace has residue zero. On the second slot,
$$
 \frac{t^2P_a(D)}{[A]D}\equiv
 1+[A]tD+\left[(1+b)/A\right]\,(tD)^2\pmod{w^3}.
$$
Multiplication by the conjugate gives the unit $1+w$ modulo $w^3$. Indeed its second digit is $\operatorname{Tr}(Ab+(1+b)/A)+1=0$. The direct $S$ action is $m W(Y)^2$ by the standard integral and duality. No third unit digit contributes. The monic frame and central signs are trivial as both traces are integral and both ranks even.

Combining (2) with the reverse sum and discarding the positive factor $1/2$, one obtains
$$
 \frac{P}{W}=
 \tau(A)^{-1}\ell(A)^{-1}\Psi(a^2 A+a(1+b)/A)\,m W(Y)^2
 \frac{-1+(-1)^b\ell(1)}{1+\gamma}.                                  \tag{3}
$$
The numerator and denominator of the final fraction have modulus $\sqrt2$. This accounts for all phases.

## 5. Comparison

Put $L=\ell(1)$ and $Q=\ell(a)$. Then $L^2=-1,\ Q^2=1,\ \ell(a^2)=-LQ$. With $Y=R_i$ we have $A=a$, $m=(-1)^i$ and $\gamma=-mLQ$. Formula (3) becomes
$$
 \frac{P}{W}=-\tau(a^2)
 \begin{cases}1&mQ=1,\\ L&mQ=-1.\end{cases}
$$
This is [S6q-mixed §5](S6q-mixed.md) because $\Psi(i a)=m$ and $\Psi(i)=1$. For $Y=C_\pm$ let $p_\pm=\pm\mathrm i$ be the first value on the ordinary test. We have $A=a^2,\ m=-p_\pm,\ \gamma=mQ$, and $W(Y)^2=w_\pm^2$ for the chosen shifts $w_\pm=\exp(\mp2\pi\mathrm i/16)$ by the raw quartic sum in S6q-matrix §4.2. Equation (3) gives
$$
 \frac{P}{W}=w_\pm^2\tau(a)
 \begin{cases}L&L=p_\pm Q,\\ -1&L=-p_\pm Q.\end{cases}
$$
This is [S6q-monodrop](S6q-monodrop.md). It compares all four coordinates in each family and reads the three different residue twists within each of the four groups. In particular the residue normalization at the start of this note is determined by the equal-level tests.
