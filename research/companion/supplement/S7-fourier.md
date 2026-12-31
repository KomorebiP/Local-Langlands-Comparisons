# A rank-one Fourier construction and a comparison of local constants

30 December 2026 · Equal characteristic · Research argument for review

I work at infinity on the affine $x$-line over $k=\mathbf F_2$, with prime $t=1/x$, geometric Frobenius and the constant-coefficient sign on $F=k((t))$. I use the Fourier kernel $\mathcal L_{\psi_k}(ux)$ with $\psi_k(1)=-1$. I fix an identification of the algebraic closure of an $\ell$-adic field with the complex numbers, $\ell\ne2$, and take phases of nonzero determinants. The standard unramified shifts can be treated formally after choosing finite-order lifts. This argument uses sheaves on a curve and rank-one class field theory. It does not use an automorphic correspondence in the target rank.

## 1. The parameter and its label

Let $H$ be any primitive character of $G_n=1+T k[T]\pmod{T^n}$, $n\ge2$. Let $A$ be the rank-one sheaf on the punctured $u$-line given by the character $H^{-1}$ at zero, trivial on the prime $u$, and trivial at infinity. I use extension by zero at $u=0$. The ray class description is elementary. The local characters on the principal units at zero and the requirement of triviality at infinity specify the global character by rational principal divisors on the projective line. For a nonzero closed point with a coordinate $d$,
$$
 A(d)=H\left(\prod_{i=0}^{[k(d):k]-1}(1-T/d^{2^i})\right).             \tag{1}
$$
Indeed the polynomial with constant term one and these roots has a simple zero there. I use $A(d)$ for the eigenvalue of geometric Frobenius. The conductor at zero is $n$.

Use the Fourier functor $\mathcal F(C)=Rp_{x!}(p_u^* C\otimes\mathcal L_{\psi_k}(ux))[1]$, with the same convention in the other direction. Set $K=\mathcal F(A)$. I use the following results from [Katz, *Travaux de Laumon*, stationary phase and Theorems 10 and 13, pp. 11–15 of the PDF](https://web.math.princeton.edu/~nmk/old/travlaumon.pdf#page=11).

* $K$ is a sheaf, lisse off zero. Its representation at infinity is the local Fourier transform from zero to infinity, irreducible of rank $n$ and Swan $n-1$. This uses the equivalence on the subcategories without inertia invariants and its slope formula.
* At zero its generic local representation is, in the Grothendieck group, the unramified $H_c^1(\mathbf G_m,A)$ plus the trivial line with a Tate twist. Inertia is unipotent. Its determinant is geometrically constant, of phase
$$
 \alpha=\operatorname{ph}\det(\mathrm{Fr}\mid H_c^1(\mathbf G_m,A)).
$$
This is exactly the [determinant calculation following Theorem 13](https://web.math.princeton.edu/~nmk/old/travlaumon.pdf#page=16). In particular the generic representation has **one more dimension** than the actual special stalk $K_0$.

Choose a constant twist $z$ with $z^n$ the inverse of the actual determinant of the generic $K$ on Frobenius. Write $X$ for the resulting representation at infinity. Its determinant is one. The $n$ choices of $z$ are distinct on $X$ by coprimality. Conversely, any irreducible Weil representation of this rank and Swan has slope $(n-1)/n$, and the inverse equivalence gives a line of Swan $n-1$ up to unramified twist. The binary residue field has no nontrivial tame character of a line. The unramified ambiguity is exactly the constant twist by the projection formula. Hence this lists every family exactly once. One may first center an input to obtain finite image, apply the equivalence, and then remove an unramified scalar on the inverse line.

## 2. The determinant rule used below

Write
$$
 D(C)=\operatorname{ph}\det(\mathrm{Fr}\mid R\Gamma_c(\mathbf A^1_{\bar k},C))^{-1}
$$
with alternating determinant. Thus $D(A)=\alpha$. I use $\mathrm{Fr}$ here, with no minus sign. The global epsilon product convention with $-\mathrm{Fr}$ differs by $(-1)^{\chi_c}$. I only apply it to differences with equal Euler characteristic, to a virtual complex with Euler characteristic zero, or after taking an even power. The positive field-size factors disappear on taking phases.

Here is the precise rule I use from [Laumon's product formula as in Lafforgue, VI.6–8](https://www.laurentlafforgue.org/math/fulltext.pdf#page=155). At a point $d$ define the local exponent for a constructible complex $B$ by
$$
 a_d(B)=\operatorname{rank}(B_{\bar\eta})-\operatorname{rank}(B_{\bar d})
             +\operatorname{Sw}_d(B_{\bar\eta}) ,
$$
using alternating ranks. At an ordinary finite point take the global differential $\mathrm du$, of order zero. Tensoring locally by an unramified line of Frobenius value $v$ multiplies the local contribution by $v^{a_d(B)}$. In particular an unramified virtual sheaf of rank zero and determinant $v$ contributes the same power when tensored with $B$. For a lisse sheaf extended by zero the exponent is rank plus Swan. For an added punctual stalk it decreases by the dimension of that stalk. These assertions follow by the unramified twist rule on the punctured trait and the inverse alternating determinant of the added stalk. They apply also to a complex by additivity. In a rank-zero quotient the order of the differential drops out of the unramified twist rule. The comparison between the local factor for extension by zero and the usual one includes an inertia-invariant determinant if invariants occur. At a puncture treated by extension by zero I use the former throughout. At a positive pure break there are no invariants.

To see why this rule works with unipotent local monodromy, filter by inertia invariants and then by the induced filtration on quotients. The successive factors are unramified. The local contribution for extension by zero is multiplicative for this filtration. Consequently, in ratios replacing a unipotent inertia representation by copies of the trivial line with the same total determinant changes nothing. The same reasoning works after tensoring by a fixed representation. This step concerns extension by zero on the curve, even when the transformed sheaf itself has a nonzero stalk at that point.

## 3. The global identity

Let $Y$ be a positive-level irreducible test, rank $m$, Swan $w$, extended to the punctured $x$-line tame at zero by the [Katz canonical extension](https://www.numdam.org/article/AIF_1986__36_4_69_0.pdf#page=15). Always extend $Y$ by zero to the affine line. Put $B=\mathcal F(Y)$ on the $u$-line. Fubini and the Fourier inversion identity give
$$
 D(K\otimes Y)=D(A\otimes B),\qquad D(B)=D(K)=1.                  \tag{2}
$$
In the first equality both transforms include the same shift. For the second, integrating over the output line reads just the zero input stalk, up to shift and a Tate twist. Both input stalks vanish.

At $x=0$ the virtual representation $zK-n$ on the punctured trait has unipotent inertia and determinant one. Hence in $(zK-n)\otimes Y$ its local contribution is one by §2. At infinity there is no change of additive conductor to account for since the two compared determinants agree. For $y=w/m\ge1$ both products have Swan $nw$ at infinity, so the Euler characteristics are equal. The twist $z$ multiplies $D(K\otimes Y)$ by $\operatorname{ph}(z)^{nw}=\alpha^{-w}$ by Grothendieck–Ogg–Shafarevich on the punctured line. This proves
$$
 \frac{W(X\otimes Y)}{W(Y)^n}
       =\alpha^{-w}\frac{D(A\otimes B)}{D(Y)^n}\qquad(y\ge1).       \tag{3}
$$
For $y<(n-1)/n$ one can instead compare two centered $X,X'$ from $A,A'$. The twist exponent is $m(n-1)$ in this comparison and the two Euler characteristics again agree.

For the standard root when $n$ is even, use the trivial line on the punctured $x$-line in place of $Y$. By (2) and the actual stalk $K_0$, $D(K|_{\mathbf G_m})=\alpha$, with compact support understood. The twisted value is $\alpha\operatorname{ph}(z)^{n-1}$. Compare with the trivial rank $n$ on the punctured line. The zero contribution cancels as before. At infinity the trivial comparison can only introduce a sign in phase from the trivial factors, and the global convention can also introduce a sign. Both disappear on taking the $n$th power. Thus
$$
                         W(X)^n=\alpha\quad(n\text{ even}).       \tag{4}
$$

## 4. All deeper tests, including the level-one boundary

For $y\ge1$ the transform $B$ is lisse near zero of rank $w$ with $B_0=H_c^1(\mathbf G_m,Y)$. Indeed there is no contribution from slopes below one at infinity in the four-term sequence of Katz, Theorem 10. Equivalently one uses vanishing cycles at that point. The compact cohomology of $Y$ is concentrated in degree one by positive break, and its dimension is $w$. Thus $\operatorname{ph}\det\mathrm{Fr}_{B_0}=D(Y)$. Moreover $B$ is lisse at all finite points if $y>1$. For $y=1$ the only possible singularities are the nonzero digits $d$ at which a twist by $\mathcal L_{\psi_k}(dx)$ gives a slope below one.

Here is the exponent at those points. After an extension of constants write $r_d$ for the dimension of the part on which this twist lowers the slope below one. Translation in the output variable corresponds to that twist in the input. The stationary-phase sequence at the translated zero gives the generic class minus the special stalk class as the local transform from infinity to zero of this lower part. The statement is in the Grothendieck group, retaining the degree-two punctual term if present. A positive slope piece of rank $r$ and Swan $s<r$ has image of rank $r-s$ and Swan $s$ by Theorem 13. A tame piece gives rank $r$ and Swan zero by Proposition 12, including the trivial line by Lemma 11. Therefore
$$
                            a_d(B)=r_d .                           \tag{5}
$$
In particular using just the drop in rank would omit the Swan of the transformed residual part.

Apply §2 to $(A-1)\otimes(B-w)$. Its Euler characteristic is zero. This follows either by the local additive conductors or from (2), $\chi_c(K\otimes Y)=-nw$, $\chi_c(A)=1-n$, $\chi_c(B)=0$ and $\chi_c(\mathbf A^1)=1$. At zero $A$ is extended by zero and has exponent $n$, so the contribution there is $D(Y)^n$. At infinity $A$ is locally trivial. The other contributions are (1) raised to (5). Since $D(B)=1$ and $D(1)=1$, this gives
$$
 D(A\otimes B)=\alpha^w D(Y)^n\prod_{[d]} A(d)^{r_d},
 \qquad
 \frac{W(X\otimes Y)}{W(Y)^n}
    =H\left(\prod_{d}(1-T/d)^{r_d}\right).                       \tag{6}
$$
In the first product take one representative per closed point. In the second take all geometric digits. For $y>1$ the product is empty. In particular this proof does not impose a bound on the conductor of the test.

One can check (5) independently by Fourier inversion. In the Grothendieck group split off the actual punctual stalk complexes of $B$ from the extension by zero on its lisse open. In the inverse transform the summand from $d$ of this open part has rank $\operatorname{rank}B+\operatorname{Sw}_d B$ and slopes below one after removing the linear character of digit $d$, by stationary phase. The punctual part contributes minus its alternating dimension in this sector because of the Fourier shift. Other finite points have different digits, and the infinity-to-infinity part has slopes greater than one. This gives precisely (5). For instance if $Y$ is itself a linear Artin–Schreier sheaf extended by zero, the punctual degree-one contribution to $B$ at the canceling digit must be included.

## 5. Ratios for lower tests

Assume $0<y<(n-1)/n$. Then $B$ is lisse on the punctured line. Its generic rank is $m$, by the Euler characteristic of the twist of $Y$ by a nonzero linear character. At zero the class on the punctured trait is the sum of the unramified $B_0$ of rank $w$ and
$$
 N=\mathcal F^{(\infty,0)}(Y_\infty),\qquad
 \dim N=m-w,\qquad \text{break}(N)=w/(m-w),
$$
by the same four-term sequence and Theorem 13. Suppose further that
$$
                         2w/(m-w)<n-1.                            \tag{7}
$$
Use an additive character at zero of conductor ideal $(u)$, reading the constant coefficient. For the local character of $A$ take $C$ linearizing it on the units of depth $\lfloor(n-1)/2\rfloor+1$, so that its value at $1+s$ there is $\psi_0(Cs)$. Thus $v(C)=-(n-1)$. Use primes on letters for another choice of $A$ and its associated data.

Apply the product formula to $(A-A')\otimes(B-m)$. The Euler characteristic is zero by (2) and the identical slopes of the two $K$'s. At infinity the local characters are both trivial, and away from zero there is no contribution. At zero the stalk vanishes and the local expression is the ratio of twists by $A_0,A'_0$ of the rank-zero virtual representation $B_{\bar\eta,0}-m$. Here $A_0$ denotes the **generic local line** at zero, as distinct from its zero stalk. Changing from $\mathrm du$ to the constant-coefficient character has no effect in this ratio because the two twisted determinants agree. By [Deligne–Henniart, 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) and (7), the ratio is $\det N(C'/C)$. In fact the two linearizing elements have the same valuation, so the unramified part of the determinant disappears. It follows that
$$
 \frac{D(A\otimes B)}{D(A'\otimes B)}
              =(\alpha/\alpha')^m\det N(C'/C).
$$
Combining with §3 and the standard calculation there, the constant twist and determinant powers cancel:
$$
 \boxed{\displaystyle
 \frac{W(X\otimes Y)/W(X)^m}{W(X'\otimes Y)/W(X')^m}
                           =\det N(C'/C).}                         \tag{8}
$$
For this ratio the harmless standard sign cancels even in odd rank, since the rank, Swan and unramified comparison are fixed. In (8) the $n$ choices of centered lift are immaterial. Hypothesis (7) is a sufficient condition for this step.

## 6. Application to all 64 binary families at rank eight

I use [the split calculation](S7-upper.md) with $n=8$. Match the arithmetic line having local character $H^{-1}$ to the split family with label $H$.

**Upper tests.** At level one the multiset in (6) gives the reciprocal polynomial of the leading test data in (1) of the split calculation. Here is the identification in the ranks needed, including repetitions. Use [S5-unit §9](S5-unit.md), [S4-four §3](S4-four.md) and the lower maps of [Through-seven](Through-seven.md). For an unramified induction of a line the digits are the conjugate leading characters on $1+tO$ on both sides by the wild-degree-one construction, with a regular tame character allowed in the stabilizer. The linear Artin–Schreier character of digit $d$ has top character $b\mapsto\psi_k(\operatorname{Tr}db)$ by the residue pairing. For the totally ramified tame cubic induction the top digit is one, since the pullback of the binary linear character has nonzero third digit and cancels that of the inducing line. For the remaining inertia components of dimension two or four the top is scalar after the unramified extension, by the break-one invariant-character argument in S5-unit. Its Frobenius orbit has size one or two. The scalar orbit is also detected over the ground field by pairing with the unramified induction of the inverse line of this orbit. The pair Swan drops below the product of ranks exactly for the common orbit. On the arithmetic side this follows on the last group. On the split side it is the scalar first cut of the conductor formula in [R §§5–6](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=25), since the two initial residual polynomials are powers of irreducibles and the graded relations are coprime exactly for different orbits. In these remaining cases the detecting rank is at most half the test rank, so the lower maps compare that pair. The multiplicity is the total rank divided by the orbit size. Dualization does not alter the leading additive digit in characteristic two. This proves the identification. Above level one (6) and the split formula are both one.

**Standard roots.** For each character the phase in (4) is computed from the coefficient of degree seven in the finite Euler polynomial. Specifically
$$
 \alpha=-2^{-3}\sum_{\substack{f(0)=1,\ \deg f=7\\ f\in k[T]}} H(f).
                                                                    \tag{9}
$$
The trace formula on the punctured line identifies its $L$-polynomial with $\det(1-Z\mathrm{Fr}\mid H_c^1)$ since the character is geometrically nontrivial. Its degree is seven by the Swan count. Expanding the Euler product with (1) gives the indicated sum as leading coefficient. The sign is $(-1)^7$ and the absolute value eight also follows from the calculation below.

Write $A_* =1+aT+bT^2+cT^3$ in this paragraph. In the sum write a polynomial as $P+T^4 Q$, $\deg P,\deg Q<4$, with $P(0)=1$, $[T^3]Q=1$. By (3) of the split note,
$$
 H(P+T^4 Q)= H(P)(-1)^{[T^3](A_*Q/P)} .
$$
Summation over the three free bits of $Q$ gives zero unless $P=A_*$. In that case it gives $-8H(A_*)$. Therefore $\alpha=H(A_*)$. In (2) of the split note the derivative sign for $A_*$ is zero, since it reads the degree-seven coefficient of $-T A_*'$ after canceling $A_*$, with the possible constant logarithmic term zero. Hence $\alpha=\theta(A_*(x))^{-1}$, exactly the split $W^8$ in [S7-matrix §1](S7-matrix.md). Each centered lift is uniquely matched by its standard root.

**Lower tests.** All positive lower levels in ranks at most four are at most $3/4$, so $2w/(m-w)\le6<7$. At depth four the character of $A$ on $1+u^4Q$ is $(-1)^{[u^3](A_*Q)}$ by the same digit calculation. We may take $C=u^{-7}A_*(u)$. Thus (8) says that at fixed $Y$ the normalized value
$$
 Q_Y(X)=W(X\otimes Y)/(W(X)^m\det Y(t^7))
$$
is a constant times a character of $1+u k[u]/(u^4)$ evaluated on $A_*$. Indeed $\det N$ has break at most three, and $C'/C$ is a unit. For tame tests the answer is already one by strict twisting. The split answers in [S7-matrix §1](S7-matrix.md) have exactly the required multiplicativity. In cyclic coordinates
$$
 A_*=(1+u)^d(1+u^3)^e\bmod u^4,\qquad
 d=a+2b\bmod4,\quad e=c+ab\bmod2 ,
$$
the nonconstant entries are $(-1)^d$ for $D,B_j$, $v^d$ for $L(v)$, $(-1)^{(1+i)d+e}$ for $R_i$, and $p^{-d}(-1)^e$ for $C_p$.

It remains to determine a constant and the values on the two generators. The three rows below suffice. The label on the right is read **only from level-one Tate sums** in [S7-lines](S7-lines.md). The lower values are independently calculated in [S7-lower-octic](S7-lower-octic.md) and [S7-octic](S7-octic.md). The labels on the left are $(g,h,j,l,r)$ there.

| Octic line | $A_*$ | $D,B_j$ | $L(v)$ | $R_i$ | $C_p$ |
|---|---|---|---|---|---|
| $(5,0,2,0,0)$ | $1$ | $1$ | $1$ | $1$ | $1$ |
| $(1,0,0,1,0)$ | $1+u$ | $-1$ | $v$ | $(-1)^{1+i}$ | $p^{-1}$ |
| $(3,0,1,0,0)$ | $1+u^3$ | $1$ | $1$ | $-1$ | $-1$ |

The tests $B_*,P$ and the remaining shallower tests are one on these rows. Thus the constant and both generator values agree. This proves all the lower identities, also on the twenty families outside the octic list. The calculation on the other 41 octics gives extra checks.

No assertion about a transfer of (6) through a length-one truncation is used here. In mixed characteristic the equality of high-level factors needs additional work.
