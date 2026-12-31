# A wild induction in rank eight and higher powers of two

Arithmetic argument for review · 30 December 2026

For residue characteristic two and $n=2^h=2m\ge8$, I construct every Swan-two inertial orbit of rank $n$ with one unramified self-twist. I use the count of [Second-layer §3](Second-layer.md) for exhaustion. For residue field $\mathbf F_2$ I compute their arithmetic factors against every smaller power-of-two test at arbitrary depth and also the rank-three tests at $n=8$. Section 4 proves a general arithmetic stability statement at an endpoint. I do not use a Langlands match to obtain these values.

## 1. The inducing field and wild irreducibility

First let $F=k((t))$, $k=\mathbf F_q$ of characteristic two. Use $\psi$ given by the absolute trace sign $\Psi$ of the constant coefficient. Write $W$ for the epsilon value at $1/2$, $\nu_z$ for the unramified character with value $z$ at $t$, and $G^x$ for the upper groups. For $\alpha,c\in k^\times$ set
$$
 u^n=(t/\alpha)(1+u),\qquad L=F(u),\qquad
 U_{\alpha,c}=\operatorname{Ind}_{W_L}^{W_F}\lambda_c,\qquad
 \lambda_c=\operatorname{AS}(c/u).
$$
The line is the sign of the action on the roots of $X^2+X=c/u$. The Eisenstein equation of $u$ has derivative $t/\alpha$, so $L/F$ is separable and totally ramified of degree $n$ with different exponent $n$. The quadratic line has break one by its simple pole. It is trivial on constants and $u$, and
$$
 \lambda_c(1+ux)=\Psi(c\bar x)\qquad (x\in O_L).
$$
Indeed constants have odd order and the norm of a root $X$ is $c/u$. The norms of $1+b/X$, $b\in k$, are $1+(b+b^2)u/c$. Their residues in the first unit digit give exactly the displayed kernel by the trace-zero criterion and nontriviality of that digit.

After extending constants to include $\mathbf F_n$, set
$$
 v^{n-1}=t/\alpha,\qquad z=u/v,\qquad z^n+z=1/v.
$$
The roots of the original equation are $v(z+b)$ for $b\in\mathbf F_n$. The extension in $z$ over the field of $v$ is totally ramified of degree $n$ by valuation. Its translations by $\mathbf F_n$ all give difference valuation two on $1/z$, hence its only positive break is one. Thus wild inertia acts transitively on the roots. Its action by translations has kernel fixing $z$ and has last break $1/(n-1)$ over the ground field.

On this kernel the transported sign lines have Artin–Schreier classes
$$
 c\big((z+b)^{n-1}+1\big),\qquad b\in\mathbf F_n.
$$
In the difference for $b\ne b'$ the coefficient of $z^{n-3}$ is $c(b^2+b'^2)\ne0$. Indeed all coefficients of $(1+Z)^{n-1}$ are one modulo two. The degree $n-2$ term reduces to degree at most $(n-2)/2<n-3$ by subtraction of Artin–Schreier coboundaries. Thus the difference has break $n-3$ in the field with uniformizer $1/z$. The individual characters have break $n-1$. These computations use the odd-pole rule of [Wild-route §4](Wild-route.md).

The lines are distinct even on $H=G^{1/(n-1)+}$, the closure of the union of groups of strictly larger index, since this corresponds to index strictly greater than one upstairs. They are permuted transitively by wild inertia. Any invariant subspace would be a sum of such lines. Thus $U_{\alpha,c}$ is irreducible on wild inertia and has exactly one unramified self-twist. The induction law gives Swan $1+(n-n+1)=2$. It is induced from a **wildly ramified** extension even though its restriction to wild inertia is irreducible.

### Distinctness and exhaustion

The weight lines for $H$ are intrinsic to the representation on wild inertia. Their permutation kernel recovers the translation extension above the maximal tame field. Choose $v_0^{n-1}=t$ and $\rho^{n-1}=\alpha$. Then $z^n+z=\rho/v_0$, and the dual space of the translation quotient consists of the Artin–Schreier classes with simple-pole coefficients $\rho\mathbf F_n$ in $1/v_0$. Indeed the trace polynomials of $bz$, $b\in\mathbf F_n$, give these classes. No nonzero difference becomes tame, since its pole has order one. The coefficient line recovers $\alpha$ by taking the $(n-1)$-st power of any nonzero element. With $\alpha$ fixed, $c$ is the leading coefficient of $z^{n-1}$ on any weight line. Different $c$ give distinct restrictions to $H$ since $n-1>1$.

These are orthogonal signed permutation representations. Their permutation determinants are trivial. The Galois action on the roots lies in the affine group of the $h$-dimensional $\mathbf F_2$-space $\mathbf F_n$ by the splitting equations. Nonidentity translations have $2^{h-1}$ transpositions and elementary transvections have $2^{h-2}$. Both numbers are even for $h\ge3$, and transvections generate the linear group by elimination. The induction determinant is consequently $\lambda_c|_{F^\times}$ by transfer. It is trivial on units and equals
$$
 \delta=\Psi(c)
$$
at $t=\alpha u^n/(1+u)$.

Twisting by the $q-1$ residue characters gives distinct unit determinants, since $n$ is coprime to $q-1$. The $(q-1)^3$ resulting orbits exhaust the torsion-one count in [Second-layer §3](Second-layer.md). Their construction and distinction do not use that count.

## 2. Which lower test cancels the last scalar?

Let $D_a$ be a determinant-one symplectic Swan-one entry of rank $m$ in the variable $t/a$ as in [Dyadic §2](Dyadic.md). I claim that the exceptional label for $U_{\alpha,c}$ is
$$
 a=\alpha c^m.
$$
For $\alpha=c=1$ this follows over $\mathbf F_2((t))$ from [Second-layer §1](Second-layer.md), since there is just one possible label. Extending constants does not change equality on the last group. Replacing $t$ by $t/a$ proves that $U_{a,1}$ agrees with $D_a$ there. I compare $U_{\alpha,c}$ directly with $U_{a,1}$.

Over enlarged finite constants choose $M=n^s$ so that $\mathbf F_M$ contains the constants needed, including the chosen $(n-1)$-st roots $\rho$ of $\alpha$ and the corresponding roots for $a$. Set $v_0^{n-1}=t$ and
$$
 Y^M+Y=1/v_0,\qquad z_\rho=\sum_{i=0}^{s-1}(\rho Y)^{n^i}.
$$
Then $z_\rho^n+z_\rho=\rho/v_0$. The field of $Y$ has last upper break $1/(n-1)$ over the ground field by the same translation calculation as before. The upper index $2/n$ goes to
$$
 J=1+M\left((n-1)\frac2n-1\right)=1+(n-2)M/n
$$
in this field. The last group in question fixes $Y$ because $2/n>1/(n-1)$.

Expand $z_\rho^{n-1}=\prod_{j=0}^{h-1}z_\rho^{2^j}$. Each degree is a sum of powers $2^{j+h i_j}$, one for each $j$, with $0\le i_j<s$. Before odd reduction the degrees are strictly less than $M$. Even degrees reduce to below $M/2<J$. Odd degrees require $i_0=0$, and the unique largest takes $i_j=s-1$ for $j\ge1$. This gives $J$. The leading reduced coefficient in $c(z_\rho^{n-1}+1)$ is $c\rho^J$, whose $n$-th power is
$$
 c^n\rho^{n+(n-2)M}=c^n\alpha^2=a^2.
$$
This agrees with the result for $U_{a,1}$. Their difference therefore vanishes on the group at $J$. The pair Swan at $D_a$ is $2m-1=n-1$ and at each $D_b$ with $b\ne a$ is $n$, by [Second-layer §1](Second-layer.md).

## 3. Standard and detecting roots

By [Deligne (1.4)–(1.5)](https://publications.ias.edu/sites/default/files/Number26.pdf#page=3) applied in characteristic two to $U_{\alpha,c}-\nu_\delta-(n-1)\mathbf1$,
$$
 W(U_{\alpha,c})=W(\nu_\delta)=\delta .
$$
The unramified exponent is $-1$ for a line at the present additive conductor. The tame twisting element for $U_{\alpha,c}$ equals $t^2/a^2$ modulo principal units. Indeed $\psi_L=\psi\circ\operatorname{Tr}_{L/F}$ is trivial on $O_L$ and reads $\Psi(x)$ on $x/u$ for $x\in k$. Integral traces have zero constant term by total ramification and even degree, and $\operatorname{Tr}(1/u)=1$ by the linear and constant polynomial coefficients. Hence $\lambda_c$ has linearizing coefficient $c/u^2$ on $uO_L$. By [Deligne–Henniart 4.6–4.7](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) its tame twisting element is $u^2/c$. In induction the constants cancel in the ratio, giving $N_{L/F}(u^2/c)=t^2/(\alpha^2 c^n)=t^2/a^2$.

Fix the sign of $D_a$ once. Its tensor with $U_{\alpha,c}$ is symplectic of determinant one, so the central value is $\pm1$ by duality. Orient $U_{\alpha,c}$ by an unramified quadratic twist if needed so that this root is $+1$. This orientation is unique among these two choices because the pair exponent $n-1$ is odd. It leaves the standard root, determinant and twisting element unchanged. It needs at most one arithmetic epsilon computation as in [Local computation](Local-computation.md).

Write $U$ for this oriented choice and normalize the determinant to one by $R_z=U\nu_z$ with $z^n=\delta$. Then
$$
 g=W(R_z\otimes D_a)=z^{n-1},\qquad
 g^n=\delta,\qquad W(R_z)=\delta z^2=\delta g^{-2}.
$$
These are all the normalized lifts with trivial determinant in the orbit. Different $z$ give different $g$. The identity $W(R_z)^m=\delta$ is an immediate check. Nontrivial residue determinants are obtained by tame twists as in §1.

### Mixed characteristic

Transfer the finished $U_{\alpha,c}$, $D_a$ and tame twists, all with breaks strictly below one, using the length-one equivalence in [Dyadic §4](Dyadic.md) and [Česnavičius–Imai §§2.4–2.11](https://arxiv.org/pdf/1504.02546#page=3). This preserves the relevant finite-group representations, restrictions to upper groups, tensor computations and epsilon values. The equal-characteristic field equation specifies the parameter **before** transfer. It is unnecessary to transfer the inducing line of break one separately. With the aligned uniformizers of Dyadic §4, $a$ and the tame twisting element have the indicated labels. In residue size two the uniformizer alignment on tame elements is automatic.

## 4. An arithmetic stability bound including equality

Let $A$ be an irreducible Weil representation over any local field of residue characteristic $p$, of single positive break $b$ whose reduced denominator is divisible by $p$. Let $V$ have determinant one, dimension $d$ and all breaks $\le b/2$. I obtain
$$
 W(V\otimes A)=W(A)^d.
$$
This includes equality at $b/2$, where a direct application of the strict inequality in Deligne–Henniart 4.6 would fail.

After an unramified twist one may take $A$ of finite image. Such twists preserve the formula because $V\otimes A$ has only break $b$, giving $d$ times the exponent of $A$ for every additive conductor. In the finite quotient of $A$, the final group at $b$ is normal abelian by the lower filtration and has no fixed vectors on $A$. By [Deligne–Henniart, Proposition 2.2](https://publications.ias.edu/sites/default/files/Number43.pdf#page=13), write $A$ as an integral virtual combination of inductions of lines $\xi$ from extensions $L/F$ such that $W_L$ contains $G^b$ and each $\xi$ is nontrivial there. Each $\xi$ is trivial above that group.

Write $\phi$ for the upper index change from $F$ to $L$ (the convex function in [Deligne–Henniart, Proposition 3.2](https://publications.ias.edu/sites/default/files/Number43.pdf#page=14)). Its value $\phi(b)$ is the break of $\xi$ and is an integer. If $L/F$ were tame this would be $e(L/F)b$, impossible since $e$ would be prime to $p$. So $L/F$ is wild. Since $G^b$ is contained in $W_L$, the last positive change of slope of $\phi$ is strictly below $b$. The convex function with $\phi(0)=0$ is therefore nonaffine on $[0,b]$, whence
$$
 \phi(b/2)<\phi(b)/2.
$$
The restriction of $V$ has all breaks at most $\phi(b/2)$ by the subgroup formula. Apply [Deligne–Henniart 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) upstairs to $V|_{W_L}-d\mathbf1$ against $\xi$. The determinant is trivial, giving ratio one. The induction constants cancel by dimension zero. Multiply with the integral coefficients to obtain the assertion. For a strict inequality on the original breaks the same result follows directly from 4.6 with no denominator hypothesis.

## 5. The binary row at every test depth

Let $k=\mathbf F_2$, so $a=\alpha=c=1$ and $\delta=-1$. Put $D=D_1$ of rank $m$ with determinant and root one, adjusting its symplectic lift by the unramified quadratic character if needed. For an irreducible test $B$ of rank $r\le m$ write $w$ for its Swan conductor. The table gives the exponent $s_0$ at this additive conductor, so the ordinary pair conductor is $nr+s_0$ and the full epsilon function is $Wq^{-s_0(s-1/2)}$. All Euler factors are one.

| Test | $s_0$ | $W(R_z\otimes B)$ |
|---|---:|---|
| Tame $B$ | $2r$ | $(-z^2)^r\det B(t^2)$ |
| Wild, $w/r\ge 2/m$ | $nw$ | $W(B)^n$ |
| $D\nu_y$, rank $m$, Swan one | $n-1$ | $z^{n-1}y^{n-1}$ |
| $n=8$, rank three, Swan one | $8$ | $W(B)^8$ |

For tame $B$ use [Deligne–Henniart 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) and the twisting element of §3. For the second row use §4, since $2/m$ has even denominator for $m\ge4$. At strict inequality use the ordinary strict version. This needs no close-fields result for high-depth tests. For the third row every such test has the indicated form by [Dyadic §2](Dyadic.md), and the pair root and unramified shifts are those of §3.

For the last row first take the orthogonal rank-three induction $B_0$ from [Dyadic §2](Dyadic.md) with no tame twist. It has unramified determinant, $W(B_0)=\pm1$, and all the possible tests are its unramified translates. The tensor $U\otimes B_0$ is orthogonal with determinant $\nu_{-1}$, so its root is $-1$ by Deligne in characteristic two and transfer thereafter. Its exponent is eight since $1/3>1/4$. The twist by $z$ contributes $z^8=-1$. Thus $W(R_z\otimes B_0)=1=W(B_0)^8$, and shifting $B_0$ multiplies both sides by the eighth power of the shifting scalar. The same argument works for **every odd Swan-one test rank** $1<r<m$ with $8$ replaced by $n$.

These cases exhaust all smaller power-of-two tests for every $n$ in the construction, and every rank through four at $n=8$. In the latter case $g^8=-1$, the detecting pair has conductor $39$, and the standard conductor is $10$ with root $-g^{-2}$. These are arithmetic constraints on any proposed matrix partner. At larger residue size the unmatched equal-depth tests still need their own phase calculation. No all-depth claim is made for the larger entry beyond the specified Swan-two orbits.

## 6. The other rank-eight orbits against rank three

I now calculate the remaining binary rank-three Swan-one test for **torsion two**. Let $E/F$ be unramified quadratic. As in [Standard §2](Standard.md) write the normalized rank-eight representation as $P=\operatorname{Ind}_{E/F}A$ with $A$ of rank four and Swan one over $E$. Let $a\in\mathbf F_4^\times$ be its label, so its tame twisting element is $t/a$. Take the rank-three entry $B$ of Swan one with determinant one over $F$. The answer is
$$
 W(P\otimes B)=W(B)^8\,\Psi_4(a),\qquad
 \Psi_4(b)=(-1)^{\operatorname{Tr}_{\mathbf F_4/\mathbf F_2} b}.
$$
In particular the extra sign is $+1$ at $a=1$ and $-1$ for $a\notin\mathbf F_2$. The formula also holds for unramified shifts of $B$ since the pair exponent is eight.

### 6.1. Reduction to a quartic Heisenberg representation

Both breaks are below one, so work in equal characteristic by §3. Start with $B_0$ the orthogonal induction from $w^3=t$ of $\operatorname{AS}(1/w)$, keeping its natural unramified normalization. Its root is $\pm1$. Its restriction $B_E$ is the corresponding induction over $E$, of determinant one since the cubic is now cyclic and the line restricts trivially to $E^\times$. Its twisting element is $t$ by [Dyadic §2](Dyadic.md). Unramified quadratic induction for $P\otimes B_0$ contributes its induction constant to the power twelve, which is one. Thus compute $W_E(A\otimes B_E)$.

Take first the symplectic $A_0$ in variable $t/a$ of [Wild-route §5](Wild-route.md). Replacing it by $A$ preserves this pair value. Indeed the unramified scalar has fourth power one by normalized determinant and the pair exponent over $E$ is four. The residue twist $\theta$ of order dividing three is trivial on $t$. By [Deligne–Henniart 4.2](https://publications.ias.edu/sites/default/files/Number43.pdf#page=20) applied to $A_0\theta-A_0$ against $B_E$ the ratio is two-primary, since $1/4<1/3$ and $\theta^4(t)=1$. It is also of order dividing three by 4.6 applied to the tame twist. Thus the ratio is one.

Adjoin $v^5=t/a$ to $E$. The permutation determinant is trivial, since inertia acts by five-cycles and fourth-power Frobenius on the fifth roots acts by two transpositions. For $V=A_0\otimes B_E$ the root on this field is $W_E(V)^5=W_E(V)$ by induction, 4.6 for the tame permutation representation and the fact that $V$ is symplectic of determinant one. The induction constant raised to the twelfth power is one by Deligne. The cubic induction for $B_E$ is still a single induction on restriction by coprimality. The compositum is $C=\mathbf F_4((s))$ with $v=a s^3$ and $w=s^5$. The cubic induction constant to the fourth power is one. It remains to compute over $C$
$$
 W_C(A_0|_{W_C}\otimes\chi),\qquad
 \chi=\operatorname{AS}(s^{-5}).
$$
The trace additive character on $C$ is the constant-coefficient sign since $t=s^{15}$.

### 6.2. A monomial expression over $C$

Use $b=a^{-1}$. The wild tower of $A_0$ over $C$, after adjoining $\mathbf F_{16}$, is
$$
 y^{16}+y=b s^{-3},\qquad Z^2+Z=y^5.
$$
For $l\in\mathbf F_{16}$ its translation lifts $T_l$ on $y$ add $(l^4 y)+(l^4 y)^2+e_l$ on $Z$, where $e_l^2+e_l=l^5$. The nontrivial central sign acts as $-1$. The preimage of the subgroup of translations $l\in\mathbf F_4$ is abelian by the commutator pairing $\operatorname{Tr}_{16/2}(l\, l'^{\,4})$. Its four characters with nontrivial central sign occur on four distinct lines. Indeed all four are interchanged transitively by translations by nondegeneracy of that pairing, and the representation has dimension four.

Choose $d\in\mathbf F_{16}$ with $d^4+d=1$, and put
$$
 x=y^4+y+d,\qquad x^4+x=b s^{-3}+1,\qquad M=C(x).
$$
The field $M/C$ has degree four, is totally ramified and is Galois with the additive group of $\mathbf F_4$. The valuation of $x$ proves the degree and the translations give the Galois action. Its unique break is three since each nonzero trace character has pole order three. The subgroup fixing $x$ preserves each of the four lines. To check Frobenius, take the lift fixing $y,Z$ acting by fourth power on constants and compose it with $T_d$. It fixes $x$. On a lift of $l\in\mathbf F_4$ Frobenius changes the central digit by $e_l^4+e_l=\operatorname{Tr}_{4/2}(l)$, while conjugating by $T_d$ changes it by $\operatorname{Tr}_{16/2}(d l)=\operatorname{Tr}_{4/2}(l)$. The changes cancel. Together with the abelian preimage these operators generate the action of the subgroup up to scalar. A line character $\lambda$ of $W_M$ thus gives
$$
 A_0|_{W_C}=\operatorname{Ind}_{W_M}^{W_C}\lambda.
$$
The permutation determinant of $M/C$ is one, so $\lambda|_{C^\times}=1$ by the determinant formula. For $\chi_M=\chi\circ N_{M/C}$ the quotient
$$
 W_C(A_0|_{W_C}\otimes\chi)=\frac{W_M(\lambda\chi_M)}{W_M(\chi_M)}
$$
follows by dividing out the induction of $\chi_M$. That induction is orthogonal of determinant one, hence has root one by Deligne.

### 6.3. The two needed unit digits

Let $\pi=sx$ be a uniformizer of $M$. Its equation $\pi^4+s^3\pi=b s+s^4$ gives
$$
 s=a\pi^4(1+\pi^9+O(\pi^{12})),\qquad
 x=b\pi^{-3}(1+O(\pi^9)).
$$
The breaks of $\lambda,\chi_M$ are respectively $6,11$ by the upper index change from $C$ to $M$, which above $3$ is $t_0\mapsto 3+4(t_0-3)$. The breaks downstairs are $15/4$ for $A_0|_{W_C}$ and $5$ for $\chi$. I claim that for $X,Y\in\mathbf F_4$,
$$
 \lambda(1+X\pi^5+Y\pi^6)=\Psi_4(aY).
$$
For these computations I use the Artin–Schreier pairing $\operatorname{AS}(f)(u)=\Psi_{\rm res}(\operatorname{res} f\,du/u)$, the first component of [Kosters–Wan, Theorem 4.5](https://arxiv.org/pdf/1607.00523#page=17), with the absolute trace sign of the residue field.

Over $M'=M\mathbf F_{16}$ the square of $\lambda$ on inertia equals the line $\operatorname{AS}(x+d)$, since $y^2+y$ is a root for this class and translation by $l\in\mathbf F_4$ shifts it by $\operatorname{Tr}_{4/2}(l)$. The square of the corresponding translation lift adds the same digit on $Z$. Thus $\lambda^2(1+B\pi^3)=\Psi_4(bB)$, descending by the trace on the unramified norm digit. Squaring $1+B\pi^3$ and using $b^2=a$ gives the asserted sixth digit.

For the fifth digit put $N=M'(y)$ and $\tau=\pi y$. Here $\tau$ is a uniformizer and
$$
 \tau^4+\pi^3\tau=D,\qquad D=\pi^4(x+d)=b\pi+O(\pi^4).
$$
Consequently $y=\tau/\pi$ has expansion $b\tau^{-3}(1+O(\tau^9))$. The restriction of $\lambda$ to $W_N$ on inertia is $\operatorname{AS}(y^5)$ from the tower. It is trivial on $1+B\tau^{11}$ for $B\in\mathbf F_{16}$ since $y^5$ has leading degree $-15$ with next term of degree at least $-6$, hence no residue pairing with this digit. The norm is
$$
 N_{N/M'}(1+B\tau^{11})\equiv1+B b^2\pi^5\bmod \pi^7.
$$
Indeed the trace of $\tau^{11}$ is $\pi^3D^2$ by the recurrence for the fourth-degree equation, starting from traces $0,0,0,\pi^3$ in degrees zero through three. In the second elementary sum the six summands agree modulo $\tau^{25}$, as the conjugates of $\tau$ differ by $l\pi$ for $l\in\mathbf F_4^\times$, of $\tau$-valuation four. Their ratios are therefore one modulo $\tau^3$, and each pair product of eleventh powers starts in degree twenty-two. Hence that sum has $\pi$-valuation at least seven. Higher sums have valuation at least $33$ in $\tau$. Taking the remaining unramified norm and using surjectivity of the residue trace proves triviality on the fifth digit. This proves the claim.

### 6.4. Evaluation of the sign

The trace character on $M$ reads $\Psi_4(\operatorname{res} H\,ds/s)$ on $H\in M$ by the trace-residue identity. Its conductor ideal is $\pi^{-8}O_M$ by different exponent twelve. Both multiplicative characters in the quotient have conductor twelve. In their Tate sums use arguments $s^{-5}u$ with $u$ a unit, since $v_M(s^{-5})=-20$. Their exterior scalar ratio is one by $\lambda|_{C^\times}=1$.

For $v_M(Z_1)\ge7$, the character $\chi_M(1+Z_1)$ equals $\psi_M(s^{-5}Z_1)$. Indeed the logarithmic derivative in the residue pairing agrees with $dZ_1$ to the required residue after multiplication by $s^{-5}$. To see the only delicate quadratic term, use
$$
 s^{-5}=a\pi^{-20}(1+\pi^9+O(\pi^{12})).
$$
The coefficient of $\pi^{19}d\pi$ in $Z_1\,dZ_1$ is zero by pairing unequal indices summing to twenty and the zero derivative at index ten. Lower indices needed for the other coefficients of $s^{-5}$ are below the initial degree thirteen of $Z_1\,dZ_1$. Cubic and higher terms have degree at least twenty. Finally $\operatorname{res}s^{-5}dZ_1=\operatorname{res}s^{-5}Z_1\,ds/s$ by differentiation.

Averaging both sums by these units therefore forces $u\equiv1\bmod\pi^5$. Write $u=1+P$ with $P=X\pi^5+Y\pi^6$ modulo $\pi^7$. The common summand relative to $u=1$ is
$$
 \Psi_4\left(\operatorname{res}s^{-5}\frac{P\,dP}{1+P}\right)
 =\Psi_4(a(XY+X^4)).
$$
Indeed $P\,dP$ gives the term of index ten paired with $\pi^9$, and $P^3dP$ gives the term of index nineteen. The numerator includes the further factor $\Psi_4(aY)$ by §6.3. Thus the desired ratio is
$$
 \frac{\sum_{X,Y\in\mathbf F_4}\Psi_4(a(XY+X^4+Y))}
      {\sum_{X,Y\in\mathbf F_4}\Psi_4(a(XY+X^4))}
 =\frac{4\Psi_4(a)}4=\Psi_4(a).
$$
The sums over $Y$ force respectively $X=1$ and $X=0$. Restoring the unramified shifts proves the formula in §6. This last calculation treats only rank eight against rank three. It does not assume that a strict stability formula remains valid for a ratio of breaks equal to $4/3$.
