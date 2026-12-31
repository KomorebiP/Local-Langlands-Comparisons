# Swan six, the nonfixed quartic characters at distance one quarter

30 December 2026 · Equal-level comparison for review

I treat the six full-degree torsion-two families with $c=1$ and **binary** second label $a$, against the two tests of matching second label $b=a$. This gives twelve entries of pair Swan 20. I use the assignment of [S6p-upper-two §1](S6p-upper-two.md) and the ordinary test order and centering of [S6q-matrix §4](S6q-matrix.md) and [S6q-monodrop §1](S6q-monodrop.md). The calculation on the split side works over both characteristics.

## 1. Formula

Let $F$ have residue field of order two, prime $t$, additive character $\psi$ of conductor ideal $\mathfrak p_F$ and unramified quadratic extension $E$. Put $k=\mathbf F_4$, write $\operatorname{Tr},N$ for residue trace and norm, $[z]$ for the multiplicative lift and $\Psi(z)=(-1)^{\operatorname{Tr}z}$. The centered large type $\Pi$ has first-unit function $\ell$ over $E$, and $\xi$ is the actual action of $[k^\times]$ on its inducing space. Use $W=W_F(\Pi)$. For the ordinary test $Y$ take the parameter of **its dual**,
$$
 w^4=t(1+bw+w^3),\qquad D=w^{-3},\qquad m=\theta_{Y^\vee}(1+w).
$$
In the order $R_0,R_1,C_+,C_-$ the values of $m$ are $1,-1,-i,i$, respectively. Define $d$ by
$$
 \ell(z)=m^{\operatorname{Tr}z}(-1)^{bNz}\Psi(dz)
 \qquad(z\in k).                                                  \tag{1}
$$
The first two factors give the first-unit function of the transferred binary character by the determinant calculation in §2. The ratio of two first-unit functions with the same strict character is a character of the first additive quotient. This proves existence and uniqueness of $d$ by trace duality. The character is nonfixed under Frobenius exactly when $d\notin\mathbf F_2$. I obtain
$$
 \boxed{\displaystyle
 \frac{W_F(\Pi\times Y)}{W^2}=W_F(Y)^4\,\xi(d)^{-1}
                              =m^b\xi(d)^{-1}.}                   \tag{2}
$$
The factor $m^b$ is one for either tower, even when the first-unit value is $-1$.

## 2. Building the required character

Use $K=F[D]$ with powers basis $e_j=D^j$, $0\le j<4$, and let $\lambda$ extract the last coefficient. Write $Z=P_D(T)$ for its monic polynomial in the indeterminate $T$. I use chain degrees in quarter steps for operators, so the four weights are $0,-3,-6,-9$ and $t$ has degree four. Write $\mathfrak P$ for the chain radical. On $K_E=E\otimes_F K$ use the extension of this basis over $E$, and the same letter $D$ for multiplication there. Take
$$
 B=D-t^{-1}[d]e_2\otimes\lambda,\quad \Delta=B-D,\qquad
 P_B(T)=(Z+t^{-1}[d]T^2)(Z+t^{-1}[d^2]T^2).                        \tag{3}
$$
Here $\lambda$ is extended $E$-linearly. The first factor is the companion polynomial over $E$, and the product is the characteristic polynomial over $F$. The difference $\Delta$ has degree $-1$.

Over $F$ the return $Z(B)=-t^{-1}[d]B^2$ has degree $-10$, giving the cut $y=1/4$ since the last coefficient has degree nine. In the graded relation divide the block variable $Z$ by the symbol of $t^{-1}D^2$. The resulting initial polynomial is $H^2+H+1$ in the rescaled variable $H$. In computing it, reducing $T^4$ by $P_D$ contributes a carry in $Z$ of strictly higher weight since $-10>-12$. The initial quotient is a graded field by adjoining the residue digit $d$. By [Ueda R, Proposition 6.8](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=27) this gives a degree-eight field with critical depth $1/4$ and predecessor the repeated coefficient $D$. The field contains $E$ since (3) recovers $[d]$. Its period is four. I check the identification of the powers frame with these coordinates in §3.

Transfer the binary simple character of $Y^\vee$ to the two copies of $K$ and denote it by $\theta_{D,2}$. The common group for the two-copy predecessor and the new full character is
$$
 H_0=1+\big(\mathfrak p_K\operatorname{End}_{\mathcal O_K}
                (\mathcal O_{K_E})+\mathfrak P^2\big).
$$
Indeed the old minimal cut is of index three and the new one of index one, both odd. The new strict half index already includes the first positive grade. By [R, Lemma 6.9](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=28) take the character
$$
 \theta_B(1+v)=\theta_{D,2}(1+v)
    \psi\big(\operatorname{tr}_F(\Delta v)\big)
 \qquad (1+v\in H_0).                                             \tag{4}
$$
Here $\operatorname{tr}_F$ is matrix trace over the ground field. The perturbation vanishes on the second group. The restriction to the $E$-linear centralizer gives the interior character with trace additive character, as in [S6-standard §2](S6-standard.md).

On $1+[z]w$ the old character is evaluated on the determinant over $K$, which is
$$
 1+\operatorname{Tr}_{E/F}([z])w+N_{E/F}([z])w^2 .
$$
Reducing coefficients to the indicated binary digits makes no change through the third grade. The value is $m^{\operatorname{Tr}z}(-1)^{bNz}$, since the second field digit has sign $(-1)^b$ and the third is trivial. For the perturbation, $tD=w/(1+bw+w^3)$ differs from $w$ by degree at least two. Thus either $[z]w$ or $[z]tD$ gives the same additional sign. In fact
$$
 \operatorname{tr}_E(\Delta [z]tD)=-[dz]\lambda(D e_2)=-[dz].
$$
Taking ground trace gives the last factor $\Psi(dz)$ in (1). This checks the whole interior character, including the first digit. It also shows that for each of the two matching tests the construction gives the **prescribed** large family, since the interior character and actual residue action $\xi$ are those of the assignment. Use the centered extension chosen there by its standard root.

## 3. Powers frame and the pair integral

Here are details of the coordinate check in (3)–(4). In the two-block description of [R, §§6.4–7.2](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=27), the reduced powers space is $f_0(T)+Z f_1(T)$ with $\deg f_i<4$, and the second block has offset $-10$. Identify this space with $K_E$ by the map
$$
 J(f_0+Z f_1)=f_0(D)-t^{-1}[d]D^2 f_1(D).
$$
It preserves the norm by residue independence of $1,d$ and sends the repeated coefficient to $D$. The actual evaluation map $C$ on the cyclic vector $1$ replaces $D^2$ here by $B^2$, since $f_i(B)1=f_i(D)1$. Thus $g=CJ^{-1}\in1+\mathfrak P^2$, because $B^2-D^2$ has degree at least $-4$ compared to $-6$ for $D^2$. This proves the field and norm identifications in the stated coordinates.

Under $J$ the powers companion is $g^{-1}Bg$. The character $\theta_B$ is fixed by $g\in H_0$. To see (4) also for that companion, take $1+v\in H_0$. Then $[v,B]$ has degree at least $-1$ since the degree-one contribution of $v$ commutes with $D$ and the rest has degree at least two. Thus
$$
 \operatorname{tr}_F\big((g^{-1}Bg-B)v\big)\in\mathfrak p_F .
$$
Indeed replacing $g^{-1}$ by one in $g^{-1}[B,g-1]v$ costs positive degree, and cyclically moving $g-1$ in the remaining trace pairs degree at least two with $[v,B]$. This proves alignment in the monic frame without a change of the first-unit function.

At the meeting the initial relation of the test is $Z$, coprime to the degree-two relation in §2. The common order has all shifts in quarters. At half cut $1/8$ the weak and strict rectangular lattices agree, and on both diagonal blocks the full inducing groups at positive level are already the terminal ones. The character lines suffice since the full groups have trivial Heisenberg quotient. Apply [R, (7.9), (7.12)–(7.13)](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=41). On this strict rectangle the two unit actions cancel the additive graph factor. Explicitly, $L'$ is reduction modulo $Z$, the projection onto the first block. Writing $v$ as a column with entries $v_0,v_1$, the operator $1+vL'$ is block lower triangular with diagonal $1+v_0,1$, and $1+L'v=1+v_0$. Hence the old transferred actions on $1+vL'$ and $(1+L'v)^{-1}$ cancel by the strict direct-sum rule. The extra trace of (4) on $vL'$ is exactly $\operatorname{tr}_F((L'B-DL')v)$ in the powers frame. It cancels the reverse phase in (7.13). The frame phases are trivial by integral traces and even multiplicities. The central sign is one.

The remaining phase comes from the inverse action on the first translation and direct action of the dual test on the second. By (3) these are
$$
 T_1=P_D(B)=-t^{-1}[d]B^2,\qquad T_2=P_B(D)=t^{-2}D^4 .
$$
The centers are trivial. In the strict standard calculation [S6-standard §1](S6-standard.md) the additive trace signs disappear on squaring. Consequently the first action after inversion is $\xi(d)^{-1}W^2$, and the second is $W(Y^\vee)^{-4}=W(Y)^4$. This proves (2).

## 4. Comparison

* For $Y=R_i$ the large tower has $\ell(z)=\Psi(ez)$ with $e$ nonbinary, so $d=e+i$. The residue action is the character $\tau$ of [S6q-towers](S6q-towers.md). Formula (2) gives $\tau((e+i)^2)$, the arithmetic quotient there.
* For $Y=C_\pm$ write $p=\pm i$. The first two factors on the right of (1) are the inverse of $g(z)=p^{\operatorname{Tr}z}(-1)^{[z\ne0]}$ of [S6q-monodrop](S6q-monodrop.md). Thus $d$ is exactly the nonbinary $s$ there. Formula (2) gives $p^{-1}\tau(s)^{-1}$, again the arithmetic quotient.

Each group contributes one nonfixed orbit of simple characters, three residue choices and two matching tests. Replacing the representative by its Frobenius conjugate changes $d$ to $d^2$ and conjugates the residue character simultaneously, preserving the result.
