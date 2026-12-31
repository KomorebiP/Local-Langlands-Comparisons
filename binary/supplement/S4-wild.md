# Six binary arithmetic orbits in rank eight at Swan four

I use the test lifts of [Fifty-seven §1](Fifty-seven.md). Thus $D$ has determinant and root one, $P=P_0\nu_p$ with $p^4=-1$ and $P_0$ orthogonal of determinant $\eta=\nu_{-1}$, and $\nu_z(t)=z$. I use the constant coefficient sign on $\mathbf F_2((t))$ and its trace pullbacks, writing $W$ for the central epsilon value. I transfer the resulting rows and equal-level tests by [Dyadic §4](Dyadic.md) only after the calculations, since all these representations have largest break strictly below one. The conclusions here concern the Weil side.

## 1. Models and exponents

Write $D_j$ for the symplectic Swan-one row of rank $j$ with root one, so $D_2=D$. Put $L_j=F(u)$ with $u^j=t(1+u)$, separately for $j=4,8$. Write $\chi_u=\operatorname{AS}(1/u)$ and let $\lambda_r$ over $L_8$ have conductor four and
$$
 \lambda_r(u)=1,\qquad \lambda_r(1+u)=r,\qquad
 \lambda_r(1+u^3)=-1,\qquad r^4=1.
$$
The units modulo $1+u^4O$ have exactly the indicated independent generators of orders four and two. The table gives the Swan exponents. Add the pair dimension for the ordinary conductor. Every pair Euler factor is one by irreducibility and unequal ranks.

| Raw lift $X$ | $\det X(t)$ | $W(X)$ | $D$ | $B_*$ | each $B_i$ | $P$ |
|---|---:|---:|---:|---:|---:|---:|
| $J=D\otimes D_4$ | $1$ | $1$ | 5 | 10 | 16 | 12 |
| $Q=\operatorname{Ind}_{L_4/F}(D_2(u)\chi_u)$ | $1$ | $-1$ | 6 | 12 | 16 | 11 |
| $M_r=\operatorname{Ind}_{L_8/F}\lambda_r$ | $r^{-1}$ | $r$ if $r^2=1$, $-1$ otherwise | 7 | 14 | 16 | 14 |

Every normalized lift is $X\nu_z$ with $z^8=\det X(t)^{-1}$. Multiply the standard root by $z^4$ and every pair root by $z$ to the displayed exponent. In particular $W(M_r\nu_z)^2=r$.

**The first tensor.** On the upper group of index $1/3$, $D$ remains irreducible by [Second-layer §1](Second-layer.md), whereas $D_4$ is trivial. The commutant there on $J$ consists of operators on the second factor. Commuting with wild inertia reduces this to scalars by wild irreducibility of $D_4$. The break is $1/2$. Against $D$ use $D\otimes D=\mathbf1\oplus\operatorname{Ad} D$, with adjoint of break $1/3$. This gives Swan $1+4=5$. Against $P_0$ use the sole break $3/8$ of $D\otimes P_0$ to get $32(3/8)=12$. Orthogonality and determinant one give the standard sign by [Deligne (1.4)–(1.5)](https://publications.ias.edu/sites/default/files/Number26.pdf#page=3) in characteristic two.

**The quartic induction.** Over $L_4$ the restriction of $D$ is $\chi_u$ times a tame representation. Indeed after the tame cubic $w^3=t$ the projective equation is $x^4+x=1/w$ with $x=u/w$. The central quadratic equation is $\operatorname{AS}(x^3)$ and $x^3=1+1/u$. The tame cubic leaves wild inertia unchanged. The upper index change above $1/3$ is $b\mapsto4b-1$ by [S3-fields §2](S3-fields.md). Hence $Q$ has sole break $1/2$. Its restriction to wild inertia is irreducible because on wild inertia it is the restriction of $\operatorname{Ind}_{L_4/F}D_2(u)$ tensored **on each coset** by the scalar character of the wild stabilizer furnished by $D$. To justify the last assertion, the wild stabilizer $H$ is normal of index four in wild inertia by the translation description. The scalar character on $H$ is invariant under the full wild inertia since $D$ acts by that scalar there. The four conjugate inducing representations on $H$ are irreducible and distinct before twisting by [S3-fields §2](S3-fields.md) and Mackey's criterion. They remain so after the common twist. The form on $Q$ is alternating by direct sum. The standard root is $-1$ by the rank-two endpoint [Binary-transfer §4](Binary-transfer.md), since the induction constant is squared, the determinant of the inducing row is one and $\chi_u$ is quadratic.

By projection onto $L_4$ the inducing tensor against $D$ has rank four and Swan two, so the induction has Swan six. Against $P_0$ I claim
$$
 (P_0|_{W_{L_4}})\chi_u \simeq P_0(u)\quad\text{up to an unramified twist}.
$$
Its sole break is $1/2$ because tensoring with the tame rank-two part gives the restriction of $P_0\otimes D$ of transformed break $4(3/8)-1$. It remains irreducible on wild inertia. In fact with $v^3=u$, $w=v^4(1+v^3)^{-1/3}$ the two projective Artin–Schreier coefficient spaces in [R4-arithmetic §2](R4-arithmetic.md) transform by
$$
 A/w\equiv(A^{1/4}+A)/v
$$
modulo Artin–Schreier differences and integral terms over algebraically closed constants. The map is invertible on each of the lines $\rho\mathbf F_4,\rho^2\mathbf F_4$ for $\rho$ of order nine, preserving the lines, since its kernel is $\mathbf F_4$. The two independent quaternion actions therefore remain. The single orbit in rank four at Swan two and torsion one proves the claim. Now $D_2(u)\otimes P_0(u)$ has Swan three, giving $3+8=11$ on induction. Here and above the Swan increment equals the inducing dimension because the different exponent is four.

**The four octic inductions.** The permutation field and its sole positive break $1/7$ are as in [S3-fields §2](S3-fields.md). The subgroup index change $8b-1$ gives break $1/2$, and the determinant follows by transfer and the even permutation action. For the standard root use the same Tate convention as [S3-fields §3](S3-fields.md) with argument $u^{-4}$. The normalized sum is
$$
 \frac14\sum_{x,y,z=0,1}r^{-x-2y}(-1)^{z+xy}(-1)^{1+x+y+z},
$$
giving the table.

Here the fraction $4/8$ alone cannot certify irreducibility. Over algebraically closed constants the splitting field has $v^7=t$, $x=u/v$, $x^8+x=1/v$. There $1/x$ is a uniformizer. The character $\lambda_{-1}$ is $\operatorname{AS}(u^{-3})$ by the residue rule. Its restriction is $\operatorname{AS}((x^7+1)^3)=\operatorname{AS}(x^{21}+1)$ by reduction. Translating $x$ by any nonzero $b\in\mathbf F_8$ changes the reduced polynomial by a polynomial of exact degree 17. The degree-20 term reduces to degree five and the degree-17 coefficient is $b^4$. Every other $\lambda_r$ differs from this one by a character of break at most two, hence at most fourteen on the splitting field by the tame step. Consequently different translates are distinguished on wild inertia of the splitting field, including when comparing different $r$. At identical translates different $r$ are distinguished by their quotient, which remains wild through tame and unramified extension. The wild inertia action on the eight lines is transitive. This proves irreducibility and mutual distinction there.

The degree-17 difference gives a nonscalar action at upper index
$$
 (1+(17-1)/8)/7=3/7.
$$
Both $D$ and $P_0$ act by scalars there, their projective breaks being $1/3$. Each tensor has no invariants at this index since each individual line has a nontrivial character after multiplying by the test scalar, by transitivity. At $1/2$ the top character cancels against either test by the common binary last character of [Second-layer §1](Second-layer.md). Thus the two Swan numbers lie in $[16(3/7),8)$ and $[32(3/7),16)$ respectively. The first is seven. In fact both tensors have a sole break. For any index above $1/3$ the test acts by an invariant scalar, so its matching weight space on $M_r$ is Weil stable and either zero or the entire space. For the second tensor use
$$
 (M_r\otimes D)\otimes(D\otimes P_0)
  =(M_r\otimes P_0)\otimes(\mathbf1\oplus\operatorname{Ad} D).
$$
The second factor on the left has rank eight and break $3/8$, so the left has the break distribution of eight copies of $M_r\otimes D$. On the right the corresponding multiplier is four, since $\operatorname{Ad}D$ has break $1/3$. Thus $8\cdot7=4\cdot14$ gives the second Swan. In this argument only the lower bound $3/7$ on every break of $M_r\otimes D$ is needed.

The $D$ exponents separate the three families. These are six torsion-one orbits, exhausting the count by [Geometry-route §1.3](Geometry-route.md). The test $B_*$ doubles the $D$ exponent by unramified induction with a tame twist. Against each $B_i$ the two top characters are distinct over the unramified quadratic by [Second-layer §1](Second-layer.md), giving the full exponent sixteen.

## 2. Central phases

Put $g=W(X\otimes D)$ on the raw lifts. I obtain the following table, where $c\in\mathbf F_4^\times$ has order three, $\xi_i(c)=\zeta^i$ in [Fifty-seven](Fifty-seven.md), and $b$ denotes the $P$ exponent from §1. The quotient notation removes the fixed final twist on $P$.

| Raw lift | $g$ | $W(X\otimes B_*)$ | $W(X\otimes B_i)$ | $W(X\otimes P)/p^b$ |
|---|---:|---:|---:|---:|
| $J$ | $\pm1$, choose $+1$ by sign | $1$ | $\zeta^i$ | $1$ |
| $Q$ | $1$ | $1$ | $\zeta^i$ | $\pm1$, choose $+1$ by sign |
| $M_r$ | $g_r$ | $g_r^2$ | $\zeta^i h_r$ | $k_r$ |

Here a sign choice means replacing the indicated raw lift by its unramified quadratic twist, affecting only the odd exponent. Indeed $J$ is orthogonal and $Q$ symplectic. Tensoring like types gives an orthogonal representation of determinant one in these cells and hence root one by Deligne. Tensoring opposite types gives a symplectic representation and hence a sign. Similarly $M_r$ with $r^2=1$ is orthogonal, giving $k_r=1$ and $g_r=\pm1$ with sign again freely selectable.

**The unramified induction.** Write $E/F$ for the unramified quadratic and $D_a$ over $E$ for the quaternion row in variable $t/a$ with determinant one. Use $D_1=D|_{W_E}$. The inducing row of $B_*$ is $D_1\tau\nu$ with regular cubic $\tau$, $\tau(t)=1$ and $\nu(t)=-1$ by [R4-equal §1](R4-equal.md). If $s=\operatorname{Sw}(X\otimes D)$, unramified induction gives
$$
 W_E((X\otimes D)|_{W_E})=(-1)^s g^2.
$$
The cubic twist is invisible by Frobenius invariance of the tame twisting element as in R4-equal §1. The sign $\nu$ removes $(-1)^s$. This proves the $B_*$ column, also on normalized lifts.

For $B_i$ use $D_c\tau\nu$ with $\tau^2=\xi_i$ on units and $\nu(t)^2=1$. I claim the effect of $\tau$ on $U=X|_{W_E}\otimes D_c$ is exactly $\zeta^i$ for all six rows. Use [Deligne–Henniart 4.2 and 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=20). For $V$ purely of break $1/2$ and $A$ of largest break strictly smaller and determinant one, the change under $\tau$ of $W(A\otimes V)/W(V)^{\dim A}$ is trivial. Indeed each quotient has two-power order by 4.2, whereas the change has odd order by 4.6. Apply this first with $A=\operatorname{End}D_1$ and $V=U$, then with $A=X|_{W_E}\otimes D_1$ and $V=D_1\otimes D_c$, using determinant-normalized $X$ without changing the tame ratio. The common numerators imply
$$
 \left(\frac{W_E(U\tau)}{W_E(U)}\right)^4
 =\left(\frac{W_E((D_1\otimes D_c)\tau)}{W_E(D_1\otimes D_c)}\right)^{16}
 =\xi_i(c)^{16}
$$
by [R4-equal §1](R4-equal.md). Both ratios are cube roots of unity. This proves the claim. The unramified sign disappears at exponent eight upstairs. The induction constant disappears to power sixteen.

For $Q$, $U$ is orthogonal of trivial determinant, giving $W_E(U)=1$. For $J$ put $V=D_1\otimes D_c$ and $A=D_4|_{W_E}$. I give a separate argument since the break of $A$ is exactly half that of $V$. Pass to $\mathbf F_{64}((w))$ with $w^3=t$, a tame extension of degree nine over $E$. Its permutation determinant is one by odd Galois order. The quotient $W_E(A\otimes V)/W_E(V)^4$ therefore goes to its ninth power by tame twisting and induction in dimension zero. Over this field the two projective translations of $V$ are independent by the distinct coefficient lines $\mathbf F_4,\rho\mathbf F_4$, $\rho^3=c$. Frobenius acts trivially on their translation quotient. A maximal isotropic subgroup for the quaternion commutator pairing therefore gives four lines permuted transitively as in [S3-endpoint §2](S3-endpoint.md). The stabilizer of a line gives a totally ramified quartic of sole permutation break one. There the inducing line has break $1+4(3/2-1)=3$. The restriction of $A$ has break at most $3/4$ by the subgroup formula. Strict Deligne–Henniart 4.6 and determinant one now give the fourth power of the inducing root. Induction proves the ninth power of the original quotient is one. The original quotient is a sign by duality, proving $W_E(U)=1$.

**Reduction of the octic phases.** With $L=L_8$ and $L'=EL$, induction gives the exact formulas
$$
 g_r=W_L(D|_{W_L}\lambda_r),\qquad
 h_r=W_{L'}(D_c|_{W_{L'}}(\lambda_r\circ N_{L'/L})),\qquad
 k_r=W_L(P_0|_{W_L}\lambda_r).
$$
The permutation determinants are trivial. Duality gives inversion of each value on replacing $r$ by $r^{-1}$. The explicit values are
$$
 \boxed{g_r^2=r^2,\qquad h_r=-r,\qquad k_r=1.}
$$
Thus I may choose $g_r=r^{-1}$ by the unramified quadratic twist, which leaves every other displayed cell unchanged. In particular the $D$-root on each centered octic orbit has eighth power $r^{-1}$. Its eight possible values are all attained since seven is prime to eight. Thus $D$ alone separates all 32 centered octic lifts. It also separates the eight centered lifts of $J$ at its different conductor. The $P$-root does the same on $Q$. I give the line calculations for the boxed identities below. These evaluations do not establish matrix-side pair equality.

## 3. Two sums over the four-element residue field for the rank-two tests

I give details for independently checking the small sums. In this section the residue field is $k=\mathbf F_4$, $c^2+c=1$, $\Psi(x)=(-1)^{\operatorname{Tr}_{k/\mathbf F_2}x}$. For $a=c$ or $1$ use [S3-deep-arith §§1–2](S3-deep-arith.md) with $d=a^2$ and $\delta=0$.
$$
 u=dv^3,\quad h=v^8(1+dv^3)^{-1/3},\quad
 b^2+b=1/h,\quad w=1/b,\quad
 \pi=v^3(b+v^{-4}+v^{-2}+v^{-1}),\quad C=w^{-3}.
$$
Over $k((v))$ the test is induced from the quadratic extension $M=k((\pi))$, from $\rho_M=\rho\circ N_{M/k((w))}$. Here $\rho$ is trivial on constants, has conductor three and $\rho(1+Yw^2)=\Psi(Y)$. Use $\Lambda_r=\lambda_r\circ N_{M/L}$ and $R=\rho_M\Lambda_r$. The additive character on $M$ reads the residue against $\mathrm dh/h$ of valuation ten. Tame cubic restriction cubes the ratio of roots we use, by Deligne–Henniart and the trivial permutation determinant, and the quadratic induction constants cancel.

The resulting arithmetic is reproducible by these rules. In the Tate sum of a line $R$ of conductor $n$ use additive argument $C'\,U$ for units $U$ with $v_M(C')=-n-10$. Average multiplication by $1+Z$ with $v_M(Z)\ge\lceil n/2\rceil$. This leaves precisely the residues
$$
 R(1+X\pi^j)=\Psi\left(X[\pi^{n-1-j}]\,U\,H\right),\qquad
 H=\pi^n C'\frac{\mathrm dh}{h\,\mathrm d\pi},\qquad
 \lceil n/2\rceil\le j<n,\quad X=1,c.
 \tag{1}
$$
Here the bracket extracts the indicated coefficient of the full product $UH$. The surviving residues are modulo $\pi^{\lceil n/2\rceil}$. Their equal multiplicities cancel in ratios. The summand is $R(U)^{-1}\Psi([\pi^{n-1}]UH)$ and the exterior factor $R(C'^{-1})$. For both arguments below,
$$
 H=\pi^{14} C\frac{d\,v^2}{1+dv^3}\frac{\mathrm dv}{\mathrm d\pi}.
$$

For a short way to verify every norm and residue entry, compute the power series successively from
$$
 d v=\pi^2+\pi v^3+d^2v^4+v^5+v^7+O(v^{22}),\qquad
 w=v^4/(1+v^2+v^3+\pi v).
$$
The first identity follows by expanding the unit series using $1/3=43\bmod64$ in its binomial expansion. Precision modulo $\pi^{32}$ suffices. For the norm of a polynomial $U(\pi)$ to the field of $p=v,w$ with $e=2,8$ respectively, work modulo $p^m$ with $m=10,3$ respectively. Express $\pi^e$ in the basis $1,\ldots,\pi^{e-1}$ over the $p$-series ring by canceling its successive lowest coefficients with multiples of $\pi^{j\bmod e}p^{\lfloor j/e\rfloor}$ for $e\le j<em$. Form the companion matrix $T$ for multiplication by $\pi$ from this column and take $\det U(T)$ modulo $p^m$. For the $v$-norm continue to $u$ by multiplying its three evaluations at $v,cv,c^2v$ and using $v^3=u/d$. For the final norm to $L$ multiply by the coefficientwise square conjugate, leaving $u$ fixed.

**The $c$ test.** The denominator uses $D_c|_{W_{L'}}$ with no twist. Its root is one by [S3-deep-arith §1](S3-deep-arith.md), using the permutation break $1/7<1/4$ and $W_E(D_c)^8=1$. The line sums have $n=14$ and $C'=C$, with $d=c^2$. Both leading characters remain nontrivial at index thirteen. For verification, the coefficients of $H$ from degrees zero through thirteen are
$$
 (d,0,0,1,c,0,1,0,0,0,c,0,1,0).
$$
In (1) the denominator $\rho_M$ has right-hand coefficients those of $H$ itself. The additional $\Lambda_r$ contributes only at $j=13,9,7$, with coefficients $1,1,d$ respectively for $r^2=1$, and $1,1,0$ for $r^2=-1$. In this notation an entry $A$ means $X\mapsto\Psi(AX)$. The resulting checks are

| Character | $U$ | $N_{M/k((w))}U\bmod w^3$ | $N_{M/L}U\bmod u^4$ |
|---|---|---|---|
| $\rho_M$ | $1$ | $1$ | $1$ |
| $R$, $r^2=1$ | $d+d\pi^3+d\pi^4+d\pi^6$ | $c$ | $1+u+u^2$ |
| $R$, $r^2=-1$ | $d+d\pi^3+d\pi^4+c\pi^6$ | $c(1+w^2)$ | $1+u$ |

All three additive signs and all three $\rho_M(U)$ are one. The exterior ratio is $\Lambda_r(C^{-1})=r^2$ by $N_{M/L'}(w^3)=(t/a)^3$. Therefore $h_r^3=-r^3$. To remove the possible cubic ambiguity, $h_r$ belongs to $\mathbf Q(i)$ by Brauer induction. Indeed $D_c$ has rational traces over $E$ since it is determinant one and its projective image lies in the tetrahedral subgroup of rotations of the three quaternion axes. The quaternion translations and the cyclic permutation of the axes have projective orders $1,2,3$, and Frobenius over $\mathbf F_4$ acts by an even permutation by the tower equations. This gives integral traces before the order-four twist. Galois automorphisms fixing $i$ preserve the twisted character and act naturally on all Tate sums since the residue field has square cardinality and the additive values are signs. The induction constants are signs by Deligne applied to permutation representations. Hence $h_r=-r$.

**The $1$ test.** Compare $r$ with $-1$ over $L'$, obtaining $(g_r/g_{-1})^2$ by unramified restriction. The quadratic inducing lines have $n=11$, $C'=C\pi^3$ as follows also from the break $7/16$ in §1. The index changes give $5/2$, then $15/2$, then $5+2(15/2-5)=10$. For $d=1$ the first eleven coefficients of $H$ are
$$
 (1,0,0,1,1,0,0,0,0,0,0).
$$
The coefficients for $R$ in (1) in descending order $j=10,\ldots,6$ are $(1,0,0,1,0)$ for $r^2=1$ and $(1,0,0,0,1)$ for $r^2=-1$. Thus $U=1+\pi^4+x\pi^5$ or $U=1+\pi^3+x\pi^5$, respectively. In both cases the additive sign is one. List $x=0,1,c,c^2$ in order.

| $r^2$ | Coefficient of $w$ in $N_{M/k((w))}U$ | Coefficient of $w^2$ | $N_{M/k((u))}U\bmod u^4$ |
|---|---|---|---|
| $1$ | $x$ | $0,0,1,1$ | $1+xu^3$ |
| $-1$ | $x$ | $1,0,c^2,c$ | $1+u$ |

The ratio of $\rho_M$ values at corresponding units is $\Psi(x)$, since the linear coefficients match. The $\Lambda_r$ values are $\Psi(x)$ on the first line and $-1$ on the second. Thus the summands agree for $r^2=1$ against the reference and differ by $-1$ for $r^2=-1$. The exterior ratio equals one since both $N_{M/L'}w^3$ and $N_{M/L'}\pi^3$ have initial unit $1+u$ modulo $u^2$, by the quadratic norm and tame cubic norm. Consequently $(g_r/g_{-1})^6=r^2$. There is no odd-order ambiguity here either. The traces of $D$ belong to $\mathbf Q(\sqrt2)$ since the rotations permuting the three quaternion axes have orders $1,2,3,4$. Brauer induction as above gives $g_r\in\mathbf Q(i,\sqrt2)$, which contains no primitive cube root. Since $g_{-1}$ is a sign this proves $g_r^2=r^2$.

## 4. The torsion-one quartic phase

I compute $k_r/k_{-1}$ with $k_{-1}=1$ by orthogonality. Use [S3-deep-arith §5](S3-deep-arith.md) over $\mathbf F_8((s))$ with $s^3=t$. Write $A=\zeta_9+\zeta_9^{-1}$ for a primitive ninth root $\zeta_9$, so $A^3=A+1$. The inducing quartic of $P_0$ has equation
$$
 y^4+y=A/s+\delta,\qquad \delta\in\mathbf F_8.
$$
Its inducing line is quadratic. Indeed the lifts of diagonal translations square to one since the two quaternion signs coincide, and the orthogonal pairing is nondegenerate on each of the four distinct inertia weight lines because each weight is self-inverse. The line has break three and is therefore represented by
$\operatorname{AS}(B y^3+C_1 y+C_0)$ over the field of $1/y$, with $B\ne0$. The constants are in $\mathbf F_8$.

After pulling to the octic $L$, the tame base field becomes $\mathbf F_8((v))$ with $v^3=u$, $s=v^8(1+v^3)^{-1/3}$. The new quartic field $N$ has uniformizer
$$
 x=y+A^2v^{-2},\qquad \pi=(v x)^{-1},\qquad
 x^4+x=A v^{-5}+(A+A^2)v^{-2}+\delta+A v+O(v^{16}).
$$
Indeed the leading pole five proves degree four and the valuation claim. The original induction thus restricts to a single induction from $N$. The tame and unramified extension of $L$ has degree nine with unramified permutation determinant, since the inertia acts through odd order. The ratio goes to its ninth power by the equal exponents. Now induction in dimension zero reduces this power to the comparison on $N$ of
$$
 \operatorname{AS}(f)\,\alpha_N\quad\text{and}\quad\operatorname{AS}(f),
 \qquad
 f=B y^3+C_1 y+C_0+v^{-9},\quad
 \alpha_N=(\lambda_r/\lambda_{-1})\circ N_{N/L}.
$$
The first line before the additional $\alpha_N$ has break fifteen. Indeed the sole break $7/16$ on the octic pair transforms to $5/2$ and then $15/2$ as in §3. The quartic permutation break is five, giving $5+4(15/2-5)=15$. The extra factor has break at most nine by the same transformations from break two on $L$.

Here are details of the last finite calculation. Use $\Psi$ now for the absolute trace sign on $\mathbf F_8$. In solving for $v$, the required terms are obtained from
$$
 v=\pi^3v^4+\pi^4\left(A+(A+A^2)v^3+\delta v^5+Av^6+O(v^{21})\right),
 \qquad y=(v\pi)^{-1}+A^2v^{-2}.
$$
In particular $v=A\pi^4+\pi^{16}+A^4\pi^{19}+\delta A^5\pi^{24}+O(\pi^{28})$. The coefficient of the reduced pole 21 in $f$ is zero, giving $B=A^2$ by substitution. To check the reduction at this value, at $\delta=C_1=0$ the terms of pole order at least six, **before** Artin–Schreier reduction, are
$$
 (1+A+A^2)\pi^{-36}+A\pi^{-24}
 +\pi^{-18}+A^6\pi^{-15}+A^4\pi^{-12}.
$$
The change at $\delta\ne0$ affects only reduced orders below six, since its first relative degree is twenty, the pole sixteen reduces to one, and the next change in the ninth power is beyond the needed precision. The $C_1y$ term has poles of orders eight and five at most, with eight reducing to one. Thus modulo lower poles the reduced expression is $A^6\pi^{-15}+A\pi^{-9}$. For the additive character,
$$
 \pi^{-26}\frac{\mathrm ds}{s\,\mathrm d\pi}=A^6+A^3\pi^{12}+O(\pi^{16}).
$$
These formulas use $v$ through degree 34, obtained by one more substitution in the displayed recurrence.

The initial norm checks for the order-four variation are
$$
 \alpha_N(1+X\pi^9)=\Psi(A^4 X),\qquad
 \alpha_N(1+X\pi^6)=\Psi(A^2 X)
 \quad(r^2=-1).
$$
It is trivial on $1+X\pi^8$. All three values are trivial if $r^2=1$. For a direct verification write $Z=A+(A+A^2)v^3+\delta v^5+Av^6+\cdots$. The polynomial of $\pi$ over the $v$ field is $\pi^4+(v^4/Z)\pi^3+v/Z=0$. Thus the norm of $1+X\pi^j$ is the determinant of $I+XT^j$ for the corresponding companion matrix $T$ modulo $v^7$. For $j=6,8,9$ respectively this gives
$$
 1+X^4(v/Z)^6,\qquad 1,\qquad 1+Xv^6/A^3
 \pmod{v^7}.
$$
For the last trace use the ninth Newton sum. Continue by the tame cubic norm and absolute coefficient norm. This gives the trace signs above. Also $N_{N/\mathbf F_8((v))}\pi=v/Z$, so $N_{N/L}\pi$ has initial unit $1+u$ modulo $u^2$, because $\operatorname{Tr}((A+A^2)/A)=1$.

Finally use Tate argument $\pi^{-42}$ and conductor sixteen. Average on $1+\pi^8O_N$ as in (1). On this subgroup the Artin–Schreier character reads the residue against the logarithmic differential of the unit, hence its only nonzero coefficients occur at $j=15,9$ and equal $A^6,A$. Therefore the surviving unit modulo $\pi^8$ is
$$
 U=1+A^2\pi^6\quad(r^2=1),\qquad U=1+A^3\pi^6\quad(r^2=-1).
$$
Both additive signs are one. Both Artin–Schreier values are one by the vanishing differential of these squares. In the second case the extra character has value $-1$, canceled by the exterior $\alpha_N(\pi^{42})=-1$. In the first case both are one. Thus $k_r^9=1$. The traces of $P_0$ are integral by tensor induction from the rational-trace $D_c$. The Brauer argument of §3 gives $k_r\in\mathbf Q(i,\sqrt2)$, so $k_r=1$.

## 5. Unequal levels for the four octic inductions

Put $X=M_r\nu_z$, $z^8=r$. Write $Y$ for a test of rank at most four. On the specified determinant-one and root-one Swan-one lifts of ranks three and four I obtain $W(X\otimes Y)=W(X)^{\dim Y}$. For tame tests the answer is $W(X)^{\dim Y}\det Y(t^4)$ by tame twisting. For all test levels at least $2/3$ it is $W(Y)^8$. All formulas extend by unramified shifts at the pair Swan, the pair dimension times the larger level. They agree with [S4-types §1](S4-types.md) on $A_u$ for $u=r^{-1}$. Here I give the arithmetic proof.

At levels above one apply strict Deligne–Henniart. At one the argument of [S4-two §§4.2, 4.5](S4-two.md) works verbatim with a single rank-eight block on tame restriction. Indeed $X$ has one scalar last character, trivial determinant and dimension divisible by four. In the Brauer decomposition of the test the wild extensions give strict comparison and the tame extensions preserve that scalar. On the latter the common last-digit sign has exponent $\dim X/2=4$ by the norm computation there. This also treats mixed characteristic. All remaining tests have level below one and can be transferred after calculation in characteristic two.

For $D_4$ the restriction to $L=L_8$ has break one by $8(1/4)-1$. Strict comparison against $\lambda_r$ of break three and induction give the asserted fourth power.

**The cubic tests.** Take $w^3=t$. Use $C=(\operatorname{Ind}\operatorname{AS}(1/w))\eta$ and the Swan-two inductions of lines $\beta$ with $\beta(w)=-1$, $\beta(1+w)=\pm i$ of conductor three as in [S3-fields §§3–4](S3-fields.md). Over the compositum put $v^3=u$, $w=v^8(1+v^3)^{-1/3}$, and denote by $\lambda$ the norm pullback of $\lambda_r$ there. The additive differential is $v^2\mathrm dv/(1+v^3)$. For $C$ the comparison with the third power of the standard root reduces to twisting $\lambda$ by $\alpha=\operatorname{AS}(v^{-5})$, the pullback of $\operatorname{AS}(1/w)$. The tame permutation determinant and the twist by $\eta$ both disappear at even exponents. For the upper test the ratio on the raw row to the eighth power of the test root is the quotient comparing $\beta' \lambda$ with $\beta'$, where $\beta'$ is the norm pullback. Indeed the octic permutation action has break $1/7<1/3$ and trivial determinant. All induction constants cancel.

The following are the surviving Tate units. Use the averaging rule (1) with $v$ in place of $\pi$, $H=(1+v^3)^{-1}$ and Tate argument $v^{-n-2}$ for conductor $n$. The exterior factors cancel in each ratio since $\alpha(v)=\lambda(v)=1$.

| Line | $n$ | Unit $U$ |
|---|---:|---|
| $\lambda\alpha^e$, $e=0,1$ | 10 | $1+a v^3+e v^4$, $a=1$ if $r^2=1$ and $0$ otherwise |
| $\beta'$ | 14 | $1+v^6$ |
| $\beta'\lambda$ | 14 | $1+v^4+v^6$ |

For explicit checks the norm of $1+xv^3+yv^4$ to $L$ is $(1+xu)^3$ modulo $u^4$. Its logarithmic derivative has zero coefficient at degree four. Thus the first two values for $e=0,1$ agree including the additive factor. In the last two lines the norms to the $w$ field are respectively $1,1+w^2$ modulo $w^3$ and the additive signs are respectively $1,-1$. The norm of the last unit to $L$ is $(1+u^2)^3$ modulo $u^4$. Consequently the upper ratio is $r^2$ before normalization and $r^2 z^{16}=1$ after it. To check (1), on $1+v^j$ the nontrivial signs for $\lambda$ in $5\le j\le9$ occur at $9$ and also at $6$ if $r^2=-1$, by the cubic norm. For $\beta'$ in $7\le j\le13$ use the companion norm of §3 with $p=w$, $e=8$, $m=3$, or equivalently $w=v^8+v^{11}+O(v^{20})$. The signs are negative at $13,10$ only.

## 6. The quartic test at level three quarters

Let $Y$ be any rank-four Swan-three test. I prove the upper formula by separating the possible wild actions. It is irreducible on wild inertia by the coprime argument of [S3-fields §2](S3-fields.md). Take a finite-image lift and denote its wild image by $G$.

**Case of a noncentral characteristic abelian subgroup.** Its weights give a transitive system of imprimitivity for the Weil group since $G$ is transitive on the weights by irreducibility. Two blocks are impossible since a transitive quadratic permutation quotient of wild inertia stable under Weil would give a wild quadratic character of break below one. Thus there are four lines, and $Y$ is induced from a line $\gamma$ over a totally ramified quartic $H$. The permutation augmentation has dimension three, no wild invariants and no one-dimensional constituent by integrality of the Swan and the bound $3/4$. It is therefore irreducible. Its Swan is a positive integer at most two. The different exponent is this Swan plus three, hence even by differentiation in characteristic two. Therefore the permutation break is $1/3$, the index change above it is $4b-1$ and $\gamma$ has break two.

The restriction of $X$ to $H$ has break one and its last scalar character agrees with the quadratic line $\chi=\operatorname{AS}(1/\pi_H)$ there by the binary invariant-character bound of [Second-layer §1](Second-layer.md). Thus $T=X|_{W_H}\chi$ has largest break strictly less than one and determinant one. By strict Deligne–Henniart,
$$
 W_H(X|_{W_H}\gamma)=W_H(\chi\gamma)^8=W_H(\gamma)^8.
$$
For the second equality the ratio before taking powers is a fourth root by the conductor-three Tate sum on the binary field. Both characters agree on a uniformizer up to sign and have unit values of order dividing four. The ratio belongs to $\mathbf Q(i)$, is a unit away from two by duality and has absolute value one, hence a Gaussian unit. Induction gives the assertion.

**Case where every characteristic abelian subgroup of $G$ is central.** The center $Z$ acts by scalars. The group has class two since in class $l\ge3$ the penultimate lower central subgroup $\gamma_{l-1}(G)$ would be characteristic abelian and noncentral, by $[\gamma_i,\gamma_j]\subset\gamma_{i+j}$. Every noncentral element has trace zero by conjugation with a nontrivial scalar commutator. Character orthogonality gives $|G/Z|=16$. The commutator defines a perfect alternating pairing on $G/Z$ with values in the cyclic center. In particular the exponent of $G/Z$ divides four since an element of order $m$ would pair primitively with a second element, yielding a subgroup of order at least $m^2$. The subgroup generated by squares is consequently abelian, since $[a^2,b^2]=[a,b]^4=1$. It is central by hypothesis. Hence $G/Z$ is a binary symplectic space of dimension four and $G'$ has order two.

Choose a cyclic odd-order complement to $G$ in the finite inertia image. It has no fixed vector on $G/G'$. Otherwise coprime averaging would give a nonzero invariant binary character of $G$, extending to inertia trivially on the complement and then to a Weil character over some finite unramified extension by choosing a Frobenius power stabilizing it. This contradicts integrality since the break is positive and below one. As the complement fixes $Z$ pointwise, $Z=G'$ and $G$ has exponent at most four. On $G/Z$ the complement therefore has no common nonzero fixed vector. Its image has order $e=3$ or $5$ because the nontrivial irreducible binary summands for an odd cyclic action in dimension four without fixed vectors have dimensions $2+2$ or $4$. In the latter case the eigenvalue order divides fifteen and must be invariant up to Frobenius under inversion, ruling out fifteen. An odd-order automorphism acting trivially on $G/Z$ and on $Z$ is trivial, since its discrepancy from the identity is a homomorphism to $Z$ of exponent two.

Pass to $K=F(t^{1/e})$. On $G/Z$ the remaining projective inertia is elementary abelian, with positive upper jumps odd integral by Artin–Schreier theory over unramified constants. All are strictly below $3e/4$ by scalarity at the last break. Thus there is just one jump $j$, equal to one for $e=3$ and either one or three for $e=5$ by irreducibility of the order-five action. A maximal isotropic plane gives four character lines on its abelian preimage, permuted regularly by the quotient. After a possible unramified extension these give induction of a line from a totally ramified quartic with sole permutation break $j$. The line has break
$$
 j+4(3e/4-j)=3e-3j.
$$
If $j=1$ this is six or twelve. Yet its square kills the central sign and hence has break at most one on the quartic, by the subgroup formula for the elementary abelian quotient. This is impossible since over a local field of characteristic two a line of even break $2m$ has square of break $m$, by squaring principal units and perfectness of the residue field. Thus $e=5,j=3$.

No extra unramified extension is needed in this last case. Identify the projective translation space with $\mathbf F_{16}$ on which the cyclic group of order five acts by multiplication. Arithmetic Frobenius has form $x\mapsto a x^2$ because it conjugates this action to its square. Its fourth power is one. Hence it fixes at least one of the fifteen maximal isotropic planes, by orbit parity. The count is $15\cdot6/6$ by counting ordered bases. For this plane the four lines are stable as a set under the Weil group of $K$, so the stabilizer of a line supplies the required quartic there.

The restriction of $X$ to $K$ has break $5/2$ and to the last quartic still has break $5/2$ as the permutation break is three. The inducing line has break six. Strict comparison and induction in dimension zero give $W_K((X\otimes Y)|_{W_K})=W_K(Y|_{W_K})^8$. By tame twisting the original quotient raised to the fifth power is one, with the same permutation determinant contributions on both sides because the determinant is unramified and the exponents agree. It has two-power order by Deligne–Henniart 4.2 applied to $X-8\mathbf1$ against $Y$. This completes the quartic calculation.
