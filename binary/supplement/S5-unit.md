# Swan five, all level-one tests on the sixteen arithmetic families

Arithmetic calculation for review · 30 December 2026

Let $F$ have residue field $\mathbf F_2$, in either characteristic. Take a uniformizer $t$ and an additive character $\psi$ of conductor ideal $\mathfrak p_F$. Use its trace pullbacks. I treat the ten octic inductions in §§1–4, the two primitive entries in §5 and the four quartic inductions in §6. For the octic calculation write
$$
 L=F(u),\qquad u^8=t(1+u^g),\qquad g=1,3,\qquad
 X_0=\operatorname{Ind}_{L/F}\lambda,\qquad X=X_0\nu_z.
$$
Here $\lambda$ has break $5-g$ and $z^8=\lambda(t)^{-1}$. Put $\delta=\lambda(1+u^3)$, a sign for $g=1$ and one for $g=3$.

Take $Y=\operatorname{Ind}_{T/F}\beta$ for either of the following tests.

* $T/F$ is unramified of degree $f$, with residue field $k$. The line $\beta$ has break one and $\beta(1+t x)=(-1)^{\operatorname{Tr}_{k/\mathbf F_2}(d\bar x)}$, $d\in k^\times$.
* $T=F(w)$ with $w^3=t$, $k=\mathbf F_2$, $f=1$. The line $\beta$ has break three. Set $d=1$.

Let $e=e(T/F)$, so $e=1,3$ respectively. I obtain
$$
 \frac{W(X\otimes Y)}{W(Y)^8}
 =\delta^{\operatorname{Tr}_{k/\mathbf F_2}(d^{-1})}.                 \tag{1}
$$
No irreducibility of $Y$ is required. For the irreducible tests the exponent is $R_Y$ of [S5-deep](S5-deep.md) from the inverse leading digits in [S4-four §3](S4-four.md). Thus (1) gives the matrix answer when $\delta=(-1)^{a+b}$. I compute directly in both characteristics.

## 1. Induction and the permutation term

Put $\mathcal P=\operatorname{Ind}_{L/F}1$. Its determinant is trivial and its only positive break is $g/7$. Here are details valid also in mixed characteristic. The derivative at $u$ has valuation $7+g$ in $L$, since $8u^7$ has higher valuation than $gtu^{g-1}$. For a seventh root $q$ of $tu^{g-1}$ the seven nonzero differences between the other roots and $u$, divided by $q$, solve an integral equation reducing to $Z^7-1=0$. This follows on subtracting the equation at $u$ and dividing by the difference times $q^7$. The intermediate binomial coefficients of the eighth power are even, and $v_L(q)>1$. Thus the splitting field is tame over $L$ and contains ramification of index seven over $L$.

Wild inertia acts regularly on the eight letters, by transitivity from the totally ramified degree eight and trivial wild stabilizer in the splitting field. The stabilizer of $u$ contains a seven-cycle by tameness and the index seven. It acts transitively by conjugation on the nonidentity wild elements, so they all have order two. The wild group is therefore a binary vector space of dimension three. Its affine normalizer is even, and its nonzero elements form a single orbit, so there is only one positive break. The conductor-discriminant formula gives this break as $(7+g-7)/7=g/7$. The determinant of $X_0$ is $\lambda|_{F^\times}$ by transfer, trivial on units. This verifies the centering.

Now $g/7<1/2$. By [Deligne–Henniart 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) on the rank-zero difference $\mathcal P-8$,
$$
 W(\mathcal P\otimes Y)=W(Y)^8 .
$$
Let $K=LT$. The two extensions are linearly disjoint and $K/T$ has degree eight, totally ramified. Put
$$
 B=\beta\circ N_{K/T},\qquad M=\lambda\circ N_{K/L}.
$$
Using induction on the difference gives
$$
 \frac{W(X_0\otimes Y)}{W(Y)^8}=\frac{W_K(BM)}{W_K(B)}.              \tag{2}
$$
The different exponent for $K/T$ is $7+ge$ by transitivity since $K/L$ is tame of ramification index $e$. Thus the conductor ideal exponent of $\psi_K$ is $1-ge$.

## 2. Linearization of the high digits

Put $m=(8-g)e+1$ and $l=m/2$. The following coefficients $C\in T$ have $v_K(C)=-8e$.
$$
 C=
 \begin{cases}
 [d]t^{-1},&e=1,\\
 (1+cw)t^{-1},\quad c\in\{0,1\},&e=3.
 \end{cases}
$$
Brackets denote the multiplicative lift. In the cubic case choose $c$ so $\beta(1+x)=\psi_T(Cx)$ for $v_T(x)\ge2$. Such a $c$ exists by additive duality on $\mathfrak p_T^2/\mathfrak p_T^4$ and the nontrivial top digit. In the unramified case the corresponding identity holds on $\mathfrak p_T$. I claim
$$
 B(1+s)=\psi_K(Cs),\qquad s\in\mathfrak p_K^l .                    \tag{3}
$$
Indeed the trace of $s$ has $T$-valuation at least $\lfloor(l+7+ge)/8\rfloor$, giving at least one or two, respectively. I verify
$$
 N_{K/T}(1+s)\equiv 1+\operatorname{Tr}_{K/T}s
                      \pmod{\mathfrak p_T^{e+1}}.                 \tag{4}
$$
Write $E_j(s)$ for the $j$-th elementary sum of the conjugates. Its valuation is at least $\lceil jv_K(s)/8\rceil$. This handles $j\ge3$ except when $(e,g)=(3,3)$ and $j=3$. In that case $l=8$, so reducing $s/w$ to its residue gives $E_3(s)/w^3$ of residue zero by $\binom83=56$.

For $E_2$, all cross terms of two increments of depth at least $l$ vanish modulo $\mathfrak p_T^{e+1}$. This follows from $\operatorname{Tr}(s)\operatorname{Tr}(s')-\operatorname{Tr}(ss')$ and $\lfloor(2l+7+ge)/8\rfloor=e+1$. It suffices to check the following single digits, with arbitrary residue lifts as scalar multiples.

| $(e,g)$ | $l$ | digits in order of increasing $K$-valuation |
|---|---:|---|
| $(1,1)$ | 4 | $u^4$ |
| $(1,3)$ | 3 | $u^3,u^4$ |
| $(3,1)$ | 11 | $wu,u^4$ |
| $(3,3)$ | 8 | $w,u^3,u^6/w,wu,u^4$ |

These span all required digits by their consecutive valuations, with later terms covered by the elementary bound. For $w$ use $E_2(w)=28w^2$. For $u$ one has $E_2(u)=0$, and $E_2(u^4)=-4t$ from the universal Newton identities. For $g=3$, $E_2(u^3)=E_2(u^6)=0$ since the weights six and twelve cannot be made from the nonzero coefficient weights five and eight. All identities here are integral symmetric-polynomial identities before specialization. This proves (4) and (3). In particular $B$ has conductor $m$ by (3) and the conductor of $\psi_K$.

## 3. Displacement of the surviving coset

The break of $M$ is $(5-g)e$ by tame restriction. Set
$$
 h=[d]^{-1}u^3\quad(g=1),\qquad h=0\quad(g=3).
$$
Then
$$
 M(1+s)=\psi_K(Chs)\quad(s\in\mathfrak p_K^l).                    \tag{5}
$$
For $g=3$ the break is below $l$. For $g=1$ both sides are trivial above depth $4e$, by the valuations. If $e=1$ the sole digit is $s=xu^4$ with $x$ a residue lift in $T$. Both sides give the absolute sign of $\bar x$, by the unramified norm on the top digit and $\operatorname{Tr}_{K/T}(u^7)=7t$. If $e=3$ use the two digits $s=wu,u^4$. On the first, $N_{K/L}(1+wu)=1+tu^3$ is invisible to $\lambda$, and $\operatorname{Tr}_{K/T}(u^4)=0$. On the second, $M$ is $-1$ and the trace $7t$ gives the same sign. This proves (5).

Use the same Tate argument $C$ in both sums of (2). Both conductors are $m$. Averaging over $1+\mathfrak p_K^l$ in the unit sum with integrand $\chi(U)^{-1}\psi_K(CU)$ selects the unique unit coset $U\equiv1\bmod\mathfrak p_K^l$ for $B$ and $U\equiv1+h\bmod\mathfrak p_K^l$ for $BM$ by (3) and (5). The subgroup size cancels the normalization because $2l=m$. Thus (2) is
$$
 M(C^{-1})\,M(1+h)^{-1} B(1+h)^{-1}\psi_K(Ch).
$$
For $g=1$ the last additive value is one by $\operatorname{Tr}_{K/T}(u^3)=0$. Also $N_{K/T}(1+h)\equiv1\bmod t^2 O_T$, since a term of order one in $t$ would require an elementary sum of weight $3j=7$ or $8$. Hence $B(1+h)=1$. These two factors are automatic when $g=3$.

Taking norms of the coefficient gives $M(C^{-1})=\lambda(t)^{ef}$. In the unramified case the multiplicative lift has norm one, and in the cubic case the correction $N_{K/L}(1+cw)=1+c^3t$ is invisible. For $g=1$ the unramified norm of $1+h$ is $1+\operatorname{Tr}_{k/\mathbf F_2}(d^{-1})u^3\bmod u^5$ with the binary coefficient lifted to zero or one. In the cubic case it is $(1+u^3)^3$. Hence $M(1+h)=\delta^{\operatorname{Tr}_{k/\mathbf F_2}(d^{-1})}$ in all cases.

Finally the pair has pure level one and dimension $8ef$, so its unramified shift exponent is $8ef$. The centering contributes $\lambda(t)^{-ef}$, giving (1).

## 4. Identifying the two digits after length-one transfer

For the mixed-characteristic application there is a separate identification issue. The level-one lines of (1) are outside the length-one comparison. I now check which centered transferred entries give the actual mixed-characteristic octic inductions just used. Only the labels $a,b$ are needed for (1). I use the separation at the two cubic tests of Swan **two** in [S5-deep §1](S5-deep.md) and the equal-characteristic calculations in [S5-arith §§1, 5.1](S5-arith.md).

In mixed characteristic take the same octic line labels as in S5-arith, with $\lambda(u)=1$. Take $T=F(w)$ with $w^3=t$ and the lines $\beta(w)=-1$, $\beta(1+w)=\pm i$ of conductor three. These are the two cubic test orbits of Swan two. A permutation of the two labels under transfer has no effect on the fourth power or the sign quotient of the two values below. In fact their determinants are one by transfer in the determinant formula for induction, since the permutation determinant is the unramified sign and $\beta(t)=-1$.

Put $v^3=u$, choosing $w=v^8(1+v^{3g})^{-1/3}$. Then $K=LT=L(v)$ with prime $v$. The pullbacks of $\beta,\lambda$ have breaks $16-3g,15-3g$ by the upper index rule above the permutation break and by tame restriction, respectively. Equivalently for $\beta$, its break two on $T$ lies above $3g/7$ for $K/T$ and the index there is $8s-3g$. This follows by tame base change of the single permutation jump of §1. The conductor of the product is $n=17-3g$. The Tate argument is $v^{-16}$ for $\psi_K$, as in S5-arith.

The line sum for this product is identical in the two characteristics.

* The exterior values on $v^{16}$ are trivial. The norms of $v$ to $L,T$ are $u,-w$, respectively. For the second identity the cube of the norm is $-t$ and the field $T$ has no nontrivial cube roots of unity.
* All multiplicative digits in the sum agree. Indeed $v_K(2)\ge24$, and the norms modulo $u^5$ and $w^3$ are determinants of multiplication in the quotients modulo $v^{15}$ and $v^{24}$, respectively. The displayed expansions of $u,w$ agree in these quotients by uniqueness of the principal-unit cube root.
* On a term $v^{j-16}$, $0\le j<n$, the trace to $L$ is zero unless $3\mid j-16$, and otherwise equals $3u^{-m}$ for $1\le m=(16-j)/3\le5$. The traces of $u^{-m}$ to $F$ are integral and have the same residues in the two characteristics by Newton's identities for $Z^8+Z^{8-g}-t^{-1}$. Thus the additive signs agree on the same binary unit representatives.

The induction constant of $K/F$ is a common sign by duality. Indeed the permutation representation is the tensor of the two permutations, of trivial determinant by §1 and the even octic dimension. The eighth power of the test root is one in mixed characteristic as well. For this last assertion the cubic permutation constant has fourth power one, and the conductor-three Tate sum at $w^{-2}$ for the line gives $(1+\beta(1+w)^{-1})/\sqrt 2$ by summing the four units $1+A w+B w^2$. Indeed the additive sign and the inverse character on the second digit are both $(-1)^B$, since the two negative powers of $w$ have trace zero and $3B$ reduces to $B$. The centering factor $z^{16}$ agrees across characteristics by the norm formula for the determinant of the octic induction.

Consequently the fourth power and the sign quotient of the two centered cubic values agree with the equal-characteristic table. On that side, by the separation formula, these invariants are $(-1)^a$ and $(-1)^{1-b}$. They are preserved on transfer of the completed tests, whose slopes are all strictly below one. The actual mixed-characteristic inductions are thus among the transferred rows with the following labels.
$$
 g=1:\quad a=1,\quad b=1-h_0\ \text{when}\ \lambda(1+u^3)=(-1)^{h_0},
 \qquad
 g=3:\quad a=b=0 .
$$
For use in exhausting the labels one can also distinguish the actual mixed-characteristic octic families without the common induction sign. For fixed $g$ the octic field and hence the sign are fixed. The ordered pairs in the table of S5-arith §5.1 are distinct for those rows. Thus the eight $g=1$ families occupy all eight $a=1$ rows. The two $g=3$ families have real cubic values. They occupy exactly the two $a=b=0$ rows with imaginary matrix unit label by S5-deep §1. In this way (1) reads exactly $(-1)^{(a+b)R_Y}$ for the actual mixed-characteristic octic families. This argument does not require a chosen lift of a prime under reciprocity upstairs.

## 5. The primitive rows at the same tests

I give a second application of the digit argument. For the primitive $H_0,H_1$ of [S5-arith §2](S5-arith.md), centered as there, the ratio in (1) is **one** for both kinds of test, in either characteristic. The mixed-characteristic entries here are the length-one transfers. The proof uses their wild groups and their tame and Frobenius actions, which transfer since all their breaks are strictly below one.

### 5.1. Odd extension and a regular permutation

Write $X$ for one of these entries. By induction the desired ratio is $W_T(X_T\otimes\beta)/W_T(\beta)^8$. Pass to $U/T$ by adjoining $v$ with $v^9=t$ compatibly with $w=v^3$ in the cubic case and adding unramified degree three. The new ratio is the old ratio to the power $[U:T]$. Indeed the tame permutation of $U/T$ has unramified determinant since the tame ramification index is odd. The induced determinant factors in [Deligne–Henniart 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) agree by the equal dimensions and equal breaks of the numerator and denominator. The original ratio has two-power order by DH 4.2 applied to $X_T-8$ against $\beta$, since $\det X=1$ and $5e/8<e$. Thus it suffices to work over $U$. Write $\beta_U$ for the pullback of the test line, of break nine.

On $U$ we have $X_U=\operatorname{Ind}_{K/U}\alpha$ for a Galois, totally ramified octic $K/U$ with elementary abelian group $G$ of sole break five. Here is an explanation of this Galois assertion. Use the isotropic translation subgroup $\mathbf F_8$ of the projective wild group $\mathbf F_{64}$ as in [S3-fields §4.2](S3-fields.md). Its preimage gives eight lines permuted simply transitively by the translation quotient $\mathbf F_{64}/\mathbf F_8$. The tame degree nine kills the action on the projective group. The Frobenius power $2^{3f}$ preserves the subgroup and acts trivially on the quotient since $x^8+x\in\mathbf F_8$ for $x\in\mathbf F_{64}$. Thus the action of the whole Weil group on the lines centralizes the regular translation action and is itself the translation group. The line stabilizer is normal and defines $K$. The break follows from the single projective break $5/9$ over $F$. The inducing line has break $5+8(45/8-5)=10$. Moreover $\alpha|_{U^\times}=1$ by transfer since the determinant of the regular permutation is trivial.

### 5.2. Removing the inducing line

Let $B=\beta_U\circ N_{K/U}$. It has break $5+8(9-5)=37$. I claim $W_K(B\alpha)=W_K(B)$. Take $C\in U$ of valuation $-9$ linearizing $\beta_U$ on $1+\mathfrak p_U^5$ against $\psi_U$. The different exponent for $K/U$ is 42. For $s\in\mathfrak p_K^{27}$ the trace has valuation at least eight in $U$ and
$$
 N_{K/U}(1+s)\equiv1+\operatorname{Tr}_{K/U}s\bmod\mathfrak p_U^{10}.
$$
The elementary terms of degrees at least three are immediate by valuation. For the second elementary sum, group the unordered pairs by their common nonzero translation difference $\sigma\in G$. Their contribution at that difference is
$$
 \operatorname{Tr}_{K^{\langle\sigma\rangle}/U}(s\,\sigma(s)).
$$
The degree-four subextension has different exponent 18 and $s\,\sigma(s)$ has valuation at least 27 there. Thus the trace has valuation at least $\lfloor(27+18)/4\rfloor=11$. It follows that $C$ linearizes $B$ on $1+\mathfrak p_K^{27}$.

Use $C$ in both Tate sums. Averaging over $1+\mathfrak p_K^{27}$ leaves only units congruent to one modulo $\mathfrak p_K^{38-27}$. There $\alpha$ is trivial. The exterior change is $\alpha(C^{-1})=1$, proving the claim. By induction this reduces the problem to the regular permutation, whose characters form a binary vector space $\widehat G$ of dimension three. It remains to show
$$
 \prod_{\gamma\in\widehat G}
 \frac{W_U(\beta_U\gamma)}{W_U(\beta_U)}=1.                       \tag{6}
$$

### 5.3. Product over the eight displacements

Each nontrivial $\gamma$ has break five. There is a unique $h_\gamma\bmod\mathfrak p_U^5$ of valuation at least four such that
$$
 \gamma(1+s)=\psi_U(C h_\gamma s),\qquad s\in\mathfrak p_U^5.
$$
The resulting map is additive. Choose additive lifts to $\mathfrak p_U^4/\mathfrak p_U^{10}$. These exist even in mixed characteristic since $v_U(2)\ge9$. The same Tate averaging as in §3 gives the factor in (6) as
$$
 \gamma(C^{-1})\gamma(1+h_\gamma)^{-1} Q(h_\gamma),\qquad
 Q(h)=\psi_U(Ch)\,\beta_U(1+h)^{-1}.
$$
The first factors multiply to one by the trivial product of the characters. For the second, the map $(\gamma,h)\mapsto\gamma(1+h)$ is bilinear over $\mathbf F_2$ with values in the signs, since products of increments have depth at least eight. Its diagonal product is one since a basis index occurs four times and a pair of distinct indices twice among all eight vectors.

Finally
$$
 Q(h+k)/(Q(h)Q(k))=\beta_U(1+hk)
$$
for these depths since terms of degree at least three are invisible. This is a bilinear sign, again by the depth bounds and $v_U(2)\ge9$. In particular $Q(h)^4=1$ by putting $k=h$. On multiplying over all eight vectors, each basis value occurs four times and each pair correction twice. The product is one, proving (6) and the assertion for the primitive rows.

## 6. The quartic inductions at the same tests

For the rows $I,J$ of [S5-Q4](S5-Q4.md) I obtain the ratio $(-1)^{\operatorname{Tr}_{k/\mathbf F_2}(d^{-1})}$, corresponding to $a=0,b=1$. The argument works in either characteristic. Write $X=\operatorname{Ind}_{H/F}A$ after centering, so $H=F(u)$ with $u^4=t(1+u)$ and $A$ has rank two and Swan three. The permutation determinant of $H/F$ is the unramified sign and the break is $1/3$. Indeed the difference calculation of §1 with degree four gives regular translations of order four, with a tame three-cycle on the nonzero differences. On the three difference residues the Frobenius acts by squaring up to a cyclic shift. This gives the stated determinant. In particular $(\det A)|_{F^\times}=1$ by centering and transfer, since the permutation determinant is squared.

Here is why this description applies to the length-one transfers. The index-four block system of the equal-characteristic representation transfers with the representation. The corresponding quartic has the same transitive wild action, permutation conductor four and hence different exponent four. Any such quartic over the binary field is isomorphic to $H$. In fact for a prime $q$ the Eisenstein polynomial must have linear coefficient of valuation one in $F$, by the derivative valuation four. All other derivative terms have higher valuation. Thus $q^4-t(1+q)$ has valuation at least six in the quartic, using the binary residue and $v_H(2)\ge4$. Starting at $q$, the correction of valuation $m\ge2$ alters the error first at degree $m+4$ by the term $-t$ times the correction. Successive correction gives a root. The inducing block has the stated break by $4(5/8)-1=3/2$.

Put $K=HT$. Write $A_K$ for restriction and $B=\beta\circ N_{K/T}$. Applying DH 4.6 to the permutation minus four, the permutation determinant contributes at most a sign. Squaring kills this sign. As in (2), the desired quotient becomes
$$
 \frac{W_K(A_K\otimes B)}{W_K(B)^2}.                               \tag{7}
$$
The upper break of $A_K$ is $3e/2$, forcing irreducibility by integrality since $3e$ is odd. The different exponent for $K/T$ is $3+e$ and the trace additive conductor ideal exponent is $1-e$. The line $B$ has break $3e$ and is linearized by $C$ from §2 on the units of depth $l=(3e+1)/2$.

To see this last assertion apply the norm argument of §2 in degree four. At depth $l=2,5$ the trace valuations are at least one and two. All elementary terms of degree at least three vanish modulo $\mathfrak p_T^{e+1}$. For the second elementary sum the cross terms vanish since $\lfloor(2l+3+e)/4\rfloor=e+1$. The only digits needed are $u^2$ for $e=1$, and $u^3/w,u^2$ for $e=3$. Their second sums vanish to the required precision by $E_2(u^2)=-2t$ and $E_2(u^3)=3t^2$. This proves linearization and the stated break.

Choose a prime $p$ of $K$, taking $p=u$ for $e=1$. Use $\psi_0(x)=\psi_K(p^{-e}x)$ of conductor ideal $\mathfrak p_K$ and put $C_0=p^e C$, $D=-C_0$, $m=3e$. Then $v_K(D)=-m$ and $D$ linearizes the dual line on the strict group for $\psi_0$. Its residue sign is the absolute trace sign, by trace compatibility with the unramified extension when $e=1$, and by the binary residue when $e=3$.

Use the supplied local quadratic correspondence as in [S5-Q4 §3](S5-Q4.md). For $A_K$ take the companion $P_S(Z)=Z^2+xZ+y$ of the odd-index minimal type, so $v_K(x)\ge-(m-1)/2$ and $v_K(y)=-m$. The split comparison here gives
$$
 \frac{W_{K,\psi_0}(A_K\otimes B)}{W_{K,\psi_0}(B)^2}
 =(\det A_K)(C_0^{-1})\,\psi_0(y/D).                              \tag{8}
$$

For detail, use the nilpotent comparison of [S5-deep §2](S5-deep.md) as in S5-Q4. The meeting cut is $m$, the two graded relations are coprime, and the last-column difference from nilpotent has shift at least $-(m-1)/2>-m/2$. Thus the reverse graph changes cancel, with the same independent integrals and volume factors as there. For a depth-zero reference of trivial center the baseline is $W_{K,\psi_0}(B)^2$ by tame replacement. The first translation is $S+C_0$ read inversely. Its unit part $1+S/C_0$ is strict, and the character is trivial by $v_K(\operatorname{tr}(S^2)/C_0)>0$, using $\operatorname{tr}(S^2)=x^2-2y$. The center contributes the determinant shown. The reverse translation on the dual line is $1+x/D+y/D^2$, strict since its increment has valuation at least $(m+1)/2$. Its phase is $\psi_0(x+y/D)$. The frame phase cancels the $x$ term, since even $\psi_0(2x)=1$ by $v_K(2)\ge4e$. Any central sign at $-1$ is trivial by the same valuation bound and the determinant break. This gives (8).

Returning to $\psi_K$ replaces $C_0^{-1}$ in the determinant by $C^{-1}$. The resulting determinant is one by $(\det A)|_{F^\times}=1$, since $N_{K/H}(C^{-1})=N_{T/F}(C^{-1})$. In the cubic case the sign in (8) is $-1$ by the binary residue. For $e=1$ it is the absolute sign of $b_0/d$ with $b_0\in k^\times$ fixed independently of the test digit. In fact $b_0$ is the residue of $u^3y$ since $u^4/t$ has residue one. By (7) the sign is unchanged by conjugating $\beta$ under Frobenius, so $\operatorname{Tr}_{k/\mathbf F_2}(b_0/d)=\operatorname{Tr}_{k/\mathbf F_2}(b_0/d^2)$ for all $d\ne0$. Nondegeneracy of trace gives $b_0=1$. This proves the asserted quotient.

## 7. Residual tests on the primitive rows

The argument of §5 extends to $Y=\operatorname{Ind}_{T/F}(\beta\otimes R)$ with $T/F$ unramified, $\beta$ a line of break one, and $R$ of rank at most four and all slopes at most $3/4$. I obtain
$$
 W(H_i\otimes Y)=W(Y)^8,\qquad i=0,1 .
$$
I may work with irreducible $R$ and take finite-image lifts by unramified twisting. The odd degree reduction of §5.1 still applies since the numerator and denominator have equal dimension and slope one. Use $U,K,\alpha$ as there, and write $Z=\beta_U\otimes R_U$.

### 7.1. The permutation term for a general residual test

By Brauer induction on the finite group of $R_U$, write it as a virtual sum of inductions of lines $\rho$ from $V/U$ with permutation break at most $27/4$. Write $\Psi$ for the upper index change from $U$ to $V$. It is convex with $\Psi(0)=0$, by [DH §§3.2–3.3](https://publications.ias.edu/sites/default/files/Number43.pdf#page=14). By the upper group intersection rule the line $\chi=\beta_V\rho$ has break $b=\Psi(9)$, while each of the eight pullbacks $\gamma_V$ of §5.3 has break at most $\Psi(5)\le5b/9$. Indeed $\rho$ itself is trivial above $\Psi(27/4)$. For a rank-zero change the induction constants cancel. It suffices to prove
$$
 \frac{\prod_{\gamma\in\widehat G}W_V(\chi\gamma_V)}{W_V(\chi)^8}=1,
$$
where the denominator occurs once.

Let $c$ be the largest nonnegative break of the $\gamma_V$, using zero if all are tame. Put $l=\lfloor b/2\rfloor+1$ and $l'=b+1-l$. Choose a Tate argument $D$ linearizing $\chi$ at depth $l$. Choose $h_\gamma$ of valuation at least $b-c$ so $\gamma_V(1+s)=\psi_V(Dh_\gamma s)$ for $s$ of valuation at least $l'$. This is possible by $2l'>c$. As in §5.3 take these lifts additive modulo $\mathfrak p_V^{b+1}$, since $v_V(2)\ge9e(V/U)\ge b$ and $b-c\ge1$.

In the sum for $\chi$, averaging over depth $l$ leaves only units $z\equiv1\bmod\mathfrak p_V^{l'}$. In the sum for $\chi\gamma_V$ it leaves $(1+h_\gamma)z$ for the same $z$. The extra phase $\psi_V(Dh_\gamma(z-1))$ cancels $\gamma_V(z)^{-1}$ pointwise. This retains the whole middle digit also for even $b$. The quotient is therefore
$$
 \gamma_V(D^{-1})\gamma_V(1+h_\gamma)^{-1}
 \psi_V(Dh_\gamma)\chi(1+h_\gamma)^{-1}.
$$
Now $2(b-c)>c$ and $3(b-c)>b$. The first bound makes the second factor bilinear as in §5.3. The second makes the polar correction of the last two factors the bilinear sign $\chi(1+h_\gamma h_{\gamma'})$. Thus their product over all eight indices is one by exactly the basis counts of §5.3. This proves $W_U(Z\otimes\operatorname{Ind}_{K/U}1)=W_U(Z)^8$.

### 7.2. The inducing line for a general residual test

The largest break of $R_K$ is at most $5+8(27/4-5)=19$. Its projective break is at most $89/5$. Indeed for ranks up to four the only possible break of irreducible $R$ in $(2/3,3/4]$ is $3/4$ at rank four. At that break the last group acts by scalars. This follows as in [S4-wild §6](S4-wild.md) from wild irreducibility by coprimality and the centrality of the last wild group. Thus in all cases the traceless endomorphism representation has dimension at most 15 and all breaks strictly below $3/4$. Each is at most $11/15$ by Swan integrality on the corresponding piece. Applying the upper index change gives the bound $5+8(9\cdot11/15-5)=89/5$.

Use the central case of [DH 2.2](https://publications.ias.edu/sites/default/files/Number43.pdf#page=13), as in [S3-deep-arith](S3-deep-arith.md). Decompose $R_K$ into a virtual sum of inductions of lines $\rho$ from $V/K$ with the scalar subgroup of the finite image contained in every inducing subgroup. In particular each permutation has break at most $89/5$. With $a=e(V/K)$ and $\Psi$ now the index change from $K$ to $V$,
$$
 b=\Psi(37),\qquad
 \Psi(37)-\Psi(10)\ \ge\ (37-89/5)a=96a/5 .
$$
Indeed the slope of $\Psi$ is $a$ after the last permutation break. By §5.2, $B$ has break 37 on $K$. Thus $B_V\rho$ has break $b$, since $\rho$ has break at most $\Psi(19)\le19a$. The line $\alpha_V$ has break at most $\Psi(10)$.

Choose $D\in K$ linearizing $B$ on depth 19 with respect to $\psi_K$. It also linearizes it on depth 27, where §5.2 supplies $C$. Hence $D/C\equiv1\bmod\mathfrak p_K^{11}$ by trace duality and $\alpha(D^{-1})=1$. At depth $j=\lceil96a/5\rceil$ in $V$, traces have $K$-valuation at least 19. Every elementary term of degree at least two has valuation at least $\lceil2j/a\rceil>37$. Therefore $D$ linearizes $B_V$ and also $B_V\rho$ on depth $j$. It has the right Tate valuation since $b=\Psi(37)$ is beyond the permutation break, or directly by transitivity of the different.

In the two Tate sums for $B_V\rho$ and $B_V\rho\alpha_V$, average on depth $j$. Here $j>\Psi(10)$, so the surviving units are congruent to one modulo $\mathfrak p_V^{b+1-j}$. The exponent $b+1-j$ exceeds $\Psi(10)$ since $j<96a/5+1\le b-\Psi(10)+1$. Thus $\alpha_V$ is trivial on these units and $\alpha_V(D^{-1})=\alpha(D^{-1})^{[V:K]}=1$. The sums agree. Inducing back proves $W_K(Z_K\alpha)=W_K(Z_K)$ and finishes the assertion.

## 8. Residual tests on the induced rows

For the octic and quartic inductions let $T/F$ be unramified, $\beta$ a line of break one as in (1), and $R$ an irreducible parameter over $T$ of rank $r\le4$, level at most $3/4$, with $r[T:F]\le4$. I claim
$$
 \frac{W(X\otimes\operatorname{Ind}_{T/F}(\beta\otimes R))}
 {W(\operatorname{Ind}_{T/F}(\beta\otimes R))^8}
 =
 \left(\frac{W(X\otimes\operatorname{Ind}_{T/F}\beta)}
 {W(\operatorname{Ind}_{T/F}\beta)^8}\right)^r .                    \tag{9}
$$
This includes the cases of even $r$, when the quotient is one.

Let $K$ be the compositum of $T$ with the inducing field in each case. Keep the centered twist in the inducing entry $A$, of rank one or two. Apply the permutation replacement in §1 or §6 directly against the full test, still of level one. Thus (9) reduces to
$$
 \frac{W_K(A\otimes V)}{W_K(V)^{\dim A}}
 =\left(\frac{W_K(A\otimes B)}{W_K(B)^{\dim A}}\right)^r,\qquad
 B=\beta_K,\quad V=B\otimes R_K.                                   \tag{10}
$$
Both sides transform identically under additive changes by the determinant, so take a character $\psi_0$ of conductor ideal $\mathfrak p_K$. The relevant levels are as follows. Here $s$ is an upper bound, using the index change at $3/4$.
 
| Induction | level of $A$ | level $y$ of $B$ | level bound $s$ for $R_K$ |
|---|---:|---:|---:|
| octic $g=1$ | 4 | 7 | 5 |
| octic $g=3$ | 2 | 5 | 3 |
| quartic | $3/2$ | 3 | 2 |

### 8.1. Test companions

Use the local comparisons through degree four of [S5-Q4 §3](S5-Q4.md), with the quadratic input for the first slot as needed. For each constituent of $R_K^\vee$ take a matrix parameter $S_j$ of level at most $s$, including its repetitions in the characteristic polynomial. Take zero for a tame constituent. For $V^\vee$ use
$$
 D_j=C+S_j,
$$
where $C$ linearizes $B^{-1}$ on units of depth $(y+1)/2$. This is the scalar twist of the inducing type. Indeed the twist on strict increments is the trace character of $C$ since quadratic determinant terms have shift above $y$. Adding the scalar preserves the generating field and commutators, with the original lower stratum recovered by subtracting it. The central character on scalar units is the twisted center. In the repeated case use the translation reduction of [R 18.18(ii), Steps 3–4](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=125). For the action on the initial module first reduce the translating polynomial modulo the field polynomial. The error acts trivially on that module. The bound by $s$ on the residual eigenvalues is used for symmetric functions and for this reduced action. It need not hold for the nilpotent part in the terminal powers frame. For a tame constituent the powers polynomial is $(Z-C)^{r_j}$, so all traces and elementary sums below use the repeated scalar. These choices use compatibility with line twists in the degree-at-most-four input.

Write $S=\bigoplus S_j$. I need the following two bounds.
$$
 v_K(\operatorname{tr}S)\ge-\lfloor s/2\rfloor,\qquad
 v_K(E_2(S))\ge -9\ \text{when }s=5.                             \tag{11}
$$
For the first bound, the product of the centers is tame since $\det R$ has level strictly below one on $T$. Apply the strict trace formula on scalar increments of depth $\lfloor s/2\rfloor+1$ and additive duality. For the second bound the elementary estimate $-10$ improves automatically unless $R$ has level exactly $3/4$. In that case $r=4$ and $T=F$. The last scalar of $R$ restricts to the last scalar of $R_K$ of break five, since this is above the permutation jump. It agrees with that of a line over $K$ by the binary bound of [Second-layer §1](Second-layer.md). Twisting away this line reduces the level of every constituent. Choose the lower companions after this cancellation and add back the same depth-five scalar to every constituent before forming the $S_j$. Hence in the scalar twist presentation all four leading eigenvalues at level five coincide by the same parameter rule. Their second sum is zero in residue characteristic two by $\binom42=6$. This proves (11).

### 8.2. Comparing with $r$ scalar tests

As in [S5-deep §2](S5-deep.md) and (8), compare the first companion $A$ with the nilpotent reference of its dimension and trivial center. Write $P_A(Z)=Z^d+\sum_{i=1}^d a_i Z^{d-i}$, $d=\dim A$. For a line $A$ use an element linearizing it on the strict units. In the three rows the lower bounds on $v_K(a_i)$ are respectively $(-4),(-2),(-1,-3)$. At the cut $y$ **all** shifts in the powers frames and the rectangular variables are integers, since $y$ is integral. Consequently weak increments have shift at least $(y+1)/2$ and are strict. In particular the last-column difference of shift $-4$ at $y=7$ still cancels against the graph phase as in S5-deep (2). Indeed products of two increments pair trivially with this difference and the upper factor is invisible. The other rows have even better bounds. The two graded relations are coprime by the depth gap, so the same projected integral comparison applies.

For these comparisons the frame phase relative to the reference depends only on the first companion and the total multiplicity $r$. It cancels between the two sides of (10). It remains to compare the two translations.

**Forward.** The first type here is one-dimensional, including the quadratic odd-index minimal type, so the forward actions can be multiplied before evaluation. After dividing by the translation for the $r$ copies of $C$, the forward argument is
$$
 \prod_j \frac{P_{D_j}(A)}{(A-C)^{r_j}}
 =1+\sum_{i=1}^r\frac{(-1)^i E_i(S)}{(A-C)^i}.
$$
Each nonconstant term has shift strictly above the level of $A$. For the first term the respective bounds from (11) are $5,4,2$. For the second term they are $5,4,2$ again, using the generic $v_K(E_i(S))\ge-is$ together with the improvement in (11). The remaining terms have shift at least $i(y-s)$. Thus the ratio acts trivially. This calculation compares the full translations, including their centers.

**Reverse.** Write $P_A(D_j)D_j^{-d}=L(D_j)$ and put $L(C)=1+\sum_i a_i C^{-i}$. The common scalar $L(C)$ acts on the test side through the product of centers, so its action agrees with that for $r$ copies of $B^{-1}$ by tameness of $\det R_K$. Even when this scalar has shift only three at the level-seven test, this argument uses only its central action.

The remaining translation $L(D_j)/L(C)$ is strict on the test. Indeed its increment has shift at least $5,5,3$ in the three rows respectively, using the extra $y-s$ in $D_j^{-i}-C^{-i}$. The strict trace of its linear term from $a_1$ sums to
$$
 -\frac{a_1}{C L(C)}\operatorname{tr}S,
$$
of positive valuation by (11). At rank two the term from $a_2$ already has shift at least $-3+2y+(y-s)=4>y$. The strict actions thus multiply to one. This argument needs only the central action and the strict action on the test, also in the presence of repeated parameters. The forward and reverse comparisons give (10), proving (9).

## 9. Exhaustion at level one

Let $Y$ be any irreducible level-one test of rank at most four. By the inertia-orbit description, write $Y$ as unramified induction from $T$ of degree $f$ of a parameter $Y_0$ of rank $r$ irreducible on inertia. When $r=1$ this is the first line case. When $r=3$ necessarily $f=1$. The wild constituents are three lines, since their common degree is a power of two dividing three and the tame inertia quotient is cyclic. The stabilizer of a line has index three and is transitive under inertia on the cosets, so gives a totally ramified tame cubic. This is $F(w)$ with $w^3=t$, by extracting a cube root on principal units. Its line has break three and is the second case of (1).

For $r=2,4$ the restriction of $Y_0$ to wild inertia is irreducible by the odd tame orbit size. The last group acts by scalars. Indeed in a finite image its last positive lower group is central in wild inertia. By [Second-layer §1](Second-layer.md) there are at most $|k|-1$ nontrivial invariant characters of this last group in a common quotient at break one. The $|k|-1$ different break-one line digits exhaust them by local reciprocity. Hence $Y_0=\beta\otimes R$ for a line of break one with $R$ of strictly smaller level. By integrality and $r\le4$, this level is at most $3/4$. This is covered by §§7–8.

Combining the calculations with the inverse leading digit description of [S4-four §3](S4-four.md) gives
$$
 \frac{W(X\otimes Y)}{W(Y)^8}=(-1)^{(a+b)R_Y}
$$
for all sixteen families at this level. Here $R_Y$ is the absolute trace of the inverse digit for the unramified line case, one for the totally ramified cubic case, and zero in the even residual ranks by even multiplicities. The argument uses the lower-rank comparisons and split integral calculations made explicit above. In particular the roles of the scalar twist rule and of the test translations in §8 are mathematical proof obligations for review, separate from the finite digit checks for the octic table.
