# Scalar twists via a change of rank at the Fourier transform

We use no rank-eight local Langlands correspondence here. We give a formula on the arithmetic side, then an independent calculation for all 98 families of residual Swan six. We compare the 28 families of self-twist order one directly with [the split calculation](SixGraph.md), before checking all 98 against the recorded split values. The other 70 families need the split integrals underlying their tables or the unramified induction argument. Our equality of lists does not verify each archived construction of a named Weil representative.

## 1. The two-input identity

Write $F_0=\mathbf F_2((t))$, $t=1/x$, and use the constant-coefficient additive sign, of conductor ideal $(t)$. We use geometric Frobenius. On the Fourier line the local coordinate is $u$ at zero and the additive character is again the constant-coefficient sign. We work with phases of determinants and central epsilon factors, suppressing positive absolute values. Write $W$ for such a phase, and unitarize local Fourier transforms by positive unramified twists when needed.

Let $X,Y$ be irreducible Weil representations of ranks $n,m$, positive Swans $j<n,w<m$, with both determinants one. This centering is possible because character breaks are integral and the residue units are trivial. Take the local Fourier transforms
$$
 V=\mathcal F^{(\infty,0)}X,\qquad N=\mathcal F^{(\infty,0)}Y.
$$
Their ranks are $r=n-j$ and $s=m-w$, their Swans are $j,w$, and they are irreducible. Write $\delta_A=\operatorname{ph}(\det A(u))$ for a local representation at zero. Then
$$
 \boxed{W(V)=(-1)^j W(X),\qquad
        \delta_V=(-1)^r W(X)^{-1},\qquad W(V)\delta_V=(-1)^n.}       \tag{1}
$$
We have
$$
 \boxed{\begin{aligned}
 \operatorname{Sw}(X\otimes Y)&=jw+\operatorname{Sw}(V\otimes N),\\
 W(X\otimes Y)&=W(X)^w W(Y)^j W(V\otimes N).
 \end{aligned}}                                                    \tag{2}
$$
For the phase statement assume $n\ne m$. This avoids any convention concerning inertia invariants of the two tensor products. Indeed two irreducible Weil representations sharing an inertia constituent have the same dimension, since the constituent extends to its stabilizer with cyclic quotient. Thus the original pair has no invariants. The transformed pair either has unequal slopes or has equal slopes and different ranks, since $j/r=w/s$ with $r=s$ would force $n=m$. The Swan formula also holds without this restriction.

These formulas are valid for the original inputs over any local field of residue cardinality two, by first applying the length-one comparison of [Česnavičius–Imai, Theorem 2.4 and Proposition 2.11](https://arxiv.org/pdf/1504.02546#page=4). Indeed both inputs and their product have all breaks strictly below one. Choose the additive sign on the residue field in both characteristics. There is no assertion that the transformed objects themselves pass through length one.

### Proof of (1)

We use [Katz's canonical extension](https://www.numdam.org/article/AIF_1986__36_4_69_0.pdf#page=18), [Laumon's stationary phase, Theorems 10, 13 and 17 in Katz's exposition](https://web.math.princeton.edu/~nmk/old/travlaumon.pdf#page=14), and [the product formula, VI.6–8](https://www.laurentlafforgue.org/math/fulltext.pdf#page=155). These are geometric inputs on curves. We use no global automorphic correspondence. We use Fourier kernel $\mathcal L_\psi(xu)$ and shift $[1]$. At punctures we use local epsilon factors for extension by zero, denoting their phases by $e(A)$ for the constant-coefficient sign. On representations without invariants $e=W$. On a tame representation this convention gives invariance under unramified twist, including on unramified constituents. More generally the twist exponent for $e$ is the Swan conductor, because the extension-by-zero exponent is rank plus Swan and the chosen additive character has conductor ideal the maximal ideal. For an actual stalk added back, divide the global product by the determinant of minus Frobenius on that stalk, taken in the Grothendieck group.

By local Fourier inversion the transform of $V$ from zero to infinity is $X$ up to a Tate twist. There is no change $x\mapsto -x$ in this characteristic. [Theorem 17](https://web.math.princeton.edu/~nmk/old/travlaumon.pdf#page=18) gives the phase for $V$ with differential $du$ as $(-1)^n\operatorname{ph}\det X(t)$. The differential gives the constant-coefficient character scaled by $u$. Hence
$$
                   e(V)\delta_V=(-1)^n.
$$
The same formula holds for the transform $V_T$ of a determinant-one tame representation $T$ of rank $n$ at infinity. For nontrivial inertia use Theorem 13. For unramified constituents use Lemma 11 and the elementary transform of an unramified line in the opposite direction, or the extension-by-zero factor $-1$ at the constant-coefficient sign for the trivial line.

Extend $X$ to the punctured $x$-line by Katz, tame at zero. Choose a globally tame sheaf $T$ having this same germ at zero **including Frobenius**. The tame fundamental group of the punctured line is the tame decomposition group there, by Kummer covers and the split action of Frobenius. Both determinants are one. Extend both sheaves by zero, and form the virtual sheaf $A=X-T$ using the same letters for the local and global objects. The Fourier transform $\widehat A$ is lisse of virtual rank zero on the punctured $u$-line. Its germ at infinity is zero, since the equal germs at $x=0$ cancel and no slopes above one occur at $x=\infty$. Its actual stalk at zero is
$$
 C=R\Gamma_c(\mathbf G_m,X-T)[1],\qquad \operatorname{rank} C=j.
$$
Here and below the cohomology is geometric with its Frobenius action. By the four-term sequence of Theorem 10 its generic class there is $C+V-V_T$, with $C$ unramified. This retains the punctual correction even for a trivial summand of $T$.

The tame transform $V_T$ has the same inertia characters as $T$ at infinity, in the indicated local coordinates. In fact a Kummer character on $x$ transforms on $\mathbf G_m$ to its inverse on $u$ up to a constant by the change of variable $x\mapsto ux$. The character at $t=1/x$ was already the inverse. We may check this after adjoining constants. The Frobenius orbits on the inertia characters agree, so only unramified twists differ. Thus $e(V_T)=e(T)$ and $\delta_{V_T}=(-1)^n/e(T)$.

By [Katz, formula (15)](https://web.math.princeton.edu/~nmk/old/travlaumon.pdf#page=16), global reciprocity for the determinant of $\widehat A$ on the rational function $u$ gives
$$
 c\delta_V=\delta_{V_T},\qquad c=\operatorname{ph}\det(\mathrm{Fr}\mid C).
$$
The product formula for $X-T$ gives $(-1)^j c=W(X)/e(T)$. Indeed its two zero germs cancel, the determinant difference is trivial at infinity, and shifting the compact cohomology once inverts its alternating determinant. The sign comes from minus Frobenius on virtual rank $j$. The determinant of the individual transform need only be locally trivial at infinity. The determinant of the tensor of the two virtual transforms below is trivial since each virtual generic rank is zero. Substitution proves (1).

Conversely, start with any irreducible unitarized $V$ of rank $n-j$ and Swan $j$. Its inverse local transform has determinant unramified by its slope and binary residue. Theorem 17 gives the necessary and sufficient condition for the inverse transform to be centered, namely $W(V)\delta_V=(-1)^n$. For an unnormalized representative choose a twist of prime value $z$ satisfying
$$
                 z^n W(V)\delta_V=(-1)^n.
$$
Then the centered inverse has $W(X)=(-1)^j z^j W(V)$. Local transform commutes with unramified twists, so stabilizers are preserved.

### Proof of (2)

Use the same construction $B=Y-U$ with $U$ globally tame and the same zero germ as $Y$. Write $D$ for the stalk of $\widehat B$ at zero, of rank $w$, and $d$ for its Frobenius determinant phase. Write $N_U$ for the local transform of $U$ at infinity. Fourier inversion and Fubini identify
$$
 R\Gamma_c(\mathbf A^1,A\otimes B)
 \quad\text{and}\quad R\Gamma_c(\mathbf A^1,\widehat A\otimes\widehat B)
$$
up to a Tate twist. The two Fourier shifts $[1]$ cancel the shift $[-2]$ from integrating the additive kernel on the sum-zero diagonal. If the two pair Swans are $p,p'$, the Euler characteristics are
$$
                  -p+mj+nw,\qquad -p'+mj+nw-jw.
$$
For the second, expand the Swan of $(C+V-V_T)(D+N-N_U)$ and add the actual stalk rank $jw$. Equality proves the conductor assertion.

Take phases of inverse determinants of minus Frobenius on these two compact complexes. On the original line the only local term is at infinity and is
$$
 \frac{W(X\otimes Y)e(T\otimes U)}{W(X)^m W(Y)^n}.
$$
Here twisting a positive slope by a determinant-one tame representation gives just the power, by [Deligne–Henniart 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22). On the Fourier line the only term is at zero. In both products the generic rank and determinant are zero and one respectively, so the change of differential has no effect. On expanding the generic extension-by-zero factor the terms involving $C,D$ give
$$
 e(C\otimes D)\,
 \frac{W(N)^j c^w}{e(U)^j}\,
 \frac{W(V)^w d^j}{e(T)^w}.
$$
The first factor is $(-1)^{jw}$. The actual stalk $C\otimes D$ divides this by $(-1)^{jw} c^w d^j$. The other four terms give
$$
 \frac{W(V\otimes N)e(T\otimes U)}
 {W(V)^m\delta_{N_U}^{\,j}\ W(N)^n\delta_{V_T}^{\,w}}.
$$
Indeed $V_T,N_U$ are tame with unramified determinants. Removing their determinant twists in the tame comparison leaves the indicated prime-value powers. Their mutual tame product has the same inertia as $T\otimes U$. Thus, using $e(U)\delta_{N_U}=(-1)^m$ and $e(T)\delta_{V_T}=(-1)^n$, the transformed product equals
$$
 \frac{(-1)^{mj+nw} W(V\otimes N)e(T\otimes U)}{W(V)^s W(N)^r}.
$$
Substitution of (1) cancels the signs since $mj+nw+js+wr$ is even. This proves (2), including the phase at a common slope.

## 2. Higher tests for every residual Swan

In equal characteristic let $X$ have determinant one and all breaks below one, allowing reducible objects and arbitrary finite residue fields of characteristic two. For a pure test $Y$ of slope $y\ge1$ use the quotient $W(X\otimes Y)/W(Y)^n$. The following are arithmetic identities.

* If $y>1$, the quotient is one.
* Over the binary field if $y=1$, the quotient is
$$
          H_X\left(\prod_d(1+u/d)^{m_d}\right),
          \qquad H_X=(\det V)^{-1}|_{U^1}.
                                                                    \tag{3}
$$
Here $m_d$ is the multiplicity of each geometric leading digit $d$ of $Y$. For a tame $X$ the character is trivial.

To see both, take $A=X-T$ as in §1 but keep $Y$ itself, canonically extended and zero at the origin. The quotient is the original product for $A\otimes Y$ by tame twisting. The Fourier transform of $Y$ is lisse near zero because its slopes are at least one. At zero the generic and stalk ranks of $\widehat A$ are $0,j$, and its Swan is $j$. Its extension-by-zero exponent corrected by the stalk is therefore zero. The factor for $\widehat A$ itself at zero is one with the product-formula differential, since $R\Gamma_c(\mathbf A^1,\widehat A)=0$ by the vanishing input stalk and the infinity germ is zero. Tensoring there by an unramified representation keeps that factor one by the zero exponent. At infinity the product germ vanishes. Fourier inversion now gives one whenever $y>1$, because no nonzero finite singularity remains.

At $y=1$, the additional factor at a nonzero closed point $d$ is the Frobenius determinant of $\widehat A(d)$ raised to $m_d$. Indeed after translating $d$ to zero, the lost rank plus Swan, including the punctual correction, counts precisely the $m_d$-dimensional part whose slope has dropped below one after the linear twist. A piece of rank $b$ and Swan $a<b$ contributes transformed rank $b-a$ and Swan $a$ by Theorem 13 and Lemma 11. This gives $b$, including when the residual piece is tame. The determinant of $\widehat A$ at infinity is trivial and its character on units at zero is $\det V$ on principal units, with no tame factor in the binary case. Applying global reciprocity to $\prod_{\sigma}(1+u/d^\sigma)$ gives (3), one closed point at a time. No freeness assumption on the leading digit is used.

For mixed characteristic we use the proved normalized line transfer in the manuscript, in its dimension-zero version with the indicated conductor cut. At $y=1$ take one unramified digit sector $\xi_d S$ of the test, with $S$ below one. The existence of these sectors is the last-group argument of the manuscript's counting proof. Over the unramified field use the line transfer at length one with $(X-n)\otimes S$ and $\xi_d$. Induction in dimension zero gives (3). At $1<y<2$ and $v_F(2)\ge2$ take the length-two transfer of all entries directly. At $y\ge2$ strict twisting suffices.

For $\mathbf Q_2$ the remaining $1<y<2$ through test rank four can use [S7q-upper §§2–6](../S7q-upper.md) with the following replacement. That proof's use of the special slope $1-1/n$ to force irreducibility after passing to a field $J$ with first jump at least one is **unnecessary**. The restriction has determinant one and all breaks below one since $\Psi_{J/F}(1)=1$. Over the ramified $J$ the length-two argument, now valid for arbitrary reducible rows by the first paragraph above, applies. The line-field case below the cut uses the same replacement for the equal-characteristic comparison after transfer. More explicitly, if all permutation breaks of the line field $E/F$ are below one, use $a=\Psi_{E/F}(1)\le e(E/F)$ and the normalized line transfer for $X|_E-n$ at break $>\!a$. Replace the trace additive character by a compatible one on the two inducing fields since the twisted virtual determinant is trivial. In equal characteristic induce back and apply the identity just proved.

For clarity, the remaining case division for this use of [S7q-upper](../S7q-upper.md) is as follows. A test of rank at most four is either a tame-field line induction or, up to unramified induction, irreducible on wild inertia of dimension two or four. This follows by taking one wild isotypic stabilizer, extending its wild representation across the cyclic tame quotient and Frobenius, and absorbing the tame multiplicity by unramified line induction as in §3 there. In the imprimitive case two blocks give a ramified quadratic field, with first jump at least one. Four blocks without two have solvable primitive permutation group of degree four, with the regular four-group as wild image and one jump. Thus one of the two preceding reductions applies. In the primitive case §5 there gives the symplectic quotient of order $4$ or $16$. A tame fixed vector after odd extension yields blocks. Otherwise kill the odd tame action of order $q=3$ or $5$ and the odd part of Frobenius by odd unramified extension. A Frobenius-stable Lagrangian gives a field of lines. The normalized ratio descends from these odd steps by [Deligne–Henniart 4.2](https://publications.ias.edu/sites/default/files/Number43.pdf#page=20) and the unramified determinant of the tame permutation, exactly as in §3 there. With one projective jump $l<q$ the permutation breaks descend below one. For $l\ge q$ the line has break at least $2l$ by comparing its conjugate on units of depth $l$ as in §6 there. The row has break strictly below $q$ and strict twisting suffices. In the two-jump case $q=3$, the two jumps are $1,5$ and $y=7/4$. Indeed they are odd and below $6$ and the third grade has trivial tame action. A line permutation seeing only the first is below the cut. Seeing only the second gives line break $6$ and row break below $3$. Seeing both gives line break $10$ and row break below $5$. These are strict inequalities. No argument concerning rank-six or rank-seven tests in that note is needed.

The split expression for $y\ge1$ still uses the disjoint integral calculation in [S7-upper §3](../S7-upper.md) or [S6p-upper-matrix §1.1](../S6p-upper-matrix.md). For rank eight and any $j<8$ the last-column bound used there is $(i-1)y-\lfloor ij/8\rfloor\ge0$, and the reverse translation has shift at least $y$. For $y>1$ its terms after the monic cancellation have positive shift against the test parameter. The forward nonconstant terms have shift at least $i+1-ij/8>j/8$. Thus there is no residual high test above one, assuming the stated local split evaluation. At $y=1$ the character (3) must be checked against the particular split row.

## 3. Reduction of the Swan-six table to eight line twists of a quadratic

Set $n=8,j=6$, so $V$ has rank two and Swan six. Use lines $\chi_{a,b}$ on $\mathbf F_2((u))$ with prime value one, value $\mathrm i^a$ on $1+u$, value $(-1)^b$ on $1+u^3$ and triviality on $U^4$. These are all eight lines on $U^1/U^4$, for $0\le a<4$, $0\le b<2$.

For a test of rank $m$ with $w=m-1$ the transform $N$ is a line, with $N(u)=-W(Y)^{-1}$ by (1). Put $Q= W(Y)$ and write $N|_{U^1}=\chi_{a,b}|_{U^1}$. For a raw $V_0$ choose $z^8 W(V_0)\delta_{V_0}=1$, put $W=W(V_0)z^6$, and let
$$
             k=\operatorname{Sw}(V_0\chi_{a,b}),\qquad
             R=W(V_0\chi_{a,b}).
$$
Then (2) gives
$$
     \boxed{\operatorname{Sw}(XY)=6w+k,\qquad
            W(XY)=W^w Q^{6-k}R(-z)^k.}                             \tag{4}
$$
Use the following ordinary test order. Here $L(v)$ is the cubic test, $p=\pm\mathrm i$ for $C_\pm$, and $W(R_i)=1$, $W(C_\pm)=\exp(\mp2\pi\mathrm i/16)$.

| Test | $D$ | $L(\mathrm i)$ | $L(-\mathrm i)$ | $R_0$ | $R_1$ | $C_+$ | $C_-$ |
|---|---|---|---|---|---|---|---|
| $(a,b)$ | $(2,0)$ | $(3,0)$ | $(1,0)$ | $(2,1)$ | $(0,1)$ | $(1,1)$ | $(3,1)$ |

The trivial line gives the eighth value, $W(V_0)$. In the first three columns $k=6$ so $Q$ cancels. Here is a direct check on the input conventions. Read $\chi_{a,b}(1+u)$ as the inverse value of the test against the binary break-one line in (3). This is an ordinary character twist, available by [the smaller comparison](Smaller.md), without any rank-eight pair. For degree $m$ and Swan $m-1$ it can also be calculated by the standard character integral with pivot $D'+t^{-1}$, where $D'$ is the ordinary field coefficient. The normalized value at $1+u$ is
$$
 \theta(1+tD')^{-1}(-1)^{\sum_{i=2}^m \overline{t^{i-1}c_i}},
 \quad P_{D'}(Z)=Z^m+\sum c_i Z^{m-i}.
$$
This is [S7-reciprocity (3)](../S7-reciprocity.md). For the cubic the polynomial is $Z^3-t^{-2}$ with unit value $v$, giving $-v^{-1}=v$. For the quartics use [S6r-five (3)](../S6r-five.md) with its dual character inverted. The tower polynomial $Z^4-t^{-3}$ gives $(-1)^{1+i}$ and $Z^4-t^{-3}-t^{-2}Z$ gives $p^{-1}$. In each case the last digit of the transformed line follows from its Swan conductor. $D$ has the unique break-one digit.

There are no missing lower tests in this list. For ranks three and four of Swan one, strict twisting applies to $X$ against the test. For the five quartic families of Swan two, the transform $N$ has level one, strictly below half the level of $V$. Its determinant on units equals the inverse character from (3), of break at most one. It is nontrivial for the three $B_i$ and trivial for $B_*,P$. For example [S6p-lower-matrix §2](../S6p-lower-matrix.md) gives the four parameter polynomials for $D,B_*,B_i,P$. In the preceding character formula only the quadratic coefficient can contribute, with residue one on $D,B_i$ and zero on $B_*,P$. The principal-unit value at $1+tD'$ is one since its increment has shift $1/2>1/4$ and $\overline{t\operatorname{tr}((D')^2)}=0$ by Newton's identity. Thus in (2) the ratio to $W(X)^4$ is just the strict twisting determinant on the unit part of the twisting element of $V$. The prime part cancels $W(Y)^6$ by (1). Consequently this ratio equals the ratio at $D$ for the $B_i$, and is one for $B_*,P$. Tame tests always give the normalized value one. Finally (3) for $X$ is determined by $(\det V_0)^{-1}$ on $1+u,1+u^3$, since the determinant has break at most three. If the respective values are $U$ and $(-1)^C$, write $U^2=(-1)^B$. On a product of inverse leading factors with first and second elementary sums $R,E_2$ and third power sum $P_3$, the value is $U^R(-1)^{BE_2+C(P_3+R)}$, as in [S6p-assembly (1)](../S6p-assembly.md). This follows by multiplying $(1+u)^{R+2E_2}(1+u^3)^{P_3+R}$ modulo $u^4$.

## 4. Computing the transformed quadratics

### Unramified inductions

For self-twist order two take $V_0=\operatorname{Ind}_{E/K}\lambda$ with $K=\mathbf F_2((u)), E=\mathbf F_4((u))$. Write $\omega^2+\omega+1=0$. List the characters trivial on $u,U_E^4$, nontrivial on $U_E^3$, with values on
$$
       1+u,\quad 1+\omega u,\quad 1+u^3,\quad1+\omega u^3,\quad\omega
$$
of orders dividing $4,4,2,2,3$, respectively. These generators are independent by the first, second and third unit grades. Remove Frobenius-fixed characters and take one of each remaining pair. This gives $(144-4)/2=70$ families. We have $\delta_{V_0}=-1$, and the determinant on units is restriction of $\lambda$. For each probe put $\lambda'=\lambda(\chi_{a,b}\circ N_{E/K})$. Its residue character is nontrivial if $\lambda'$ is tame, since the probe cannot make a regular character fixed. At break $h$ (including tame $h=0$), Tate's sum with argument $u^{-h}$ gives
$$
 k=2h,\qquad R=-2^{-(h+1)}
 \sum_{x\in(\mathbf F_4[u]/u^{h+1})^\times}
        \lambda'(x)^{-1} (-1)^{\operatorname{Tr}_{4/2}([u^h]x)}.
$$
The minus is the unramified quadratic induction constant for our additive conductor. Indeed the induction of the trivial line is the sum of the trivial and unramified quadratic lines, whose ordinary epsilon phases have product $-1$. The sum uses ordinary line phases and the probe has prime value one.

### Self-twist order one

Use the **rank-two** correspondence and its ordinary character tests, as specified in [Smaller §1](Smaller.md). The following short list supplies enough irreducible quadratics. We do not assume injectivity of these labels. Their computed phases prove it.

For $r_0=2d+1$ take the separable Eisenstein extension $K(\pi)/K$ with
$$
          \pi^2=u(q+p\pi),\qquad B=\pi/u^{d+1},\qquad g=q+p\pi.
$$
Use the minimal period-two simple character of parameter $B$ and index $r_0$. The parameter is minimal by the odd valuation and trivial residue extension. On the strict group $1+\mathfrak P^{d+1}$ of the chain order it acts by $\psi(\operatorname{tr}BZ)$ at $1+Z$. Extend to the field by all characters $\Lambda$ on $K(\pi)^\times$ agreeing on $U^{d+1}_{K(\pi)}$ and satisfying $\Lambda(\pi)=1$. This is the ordinary odd-index one-dimensional type, with trivial residual multiplicity. It gives a supercuspidal $U$ with self-twist order one. For instance an unramified self-twist must preserve both its center and its standard factor of odd Swan $r_0$. Use for $V_0$ the quadratic Weil partner of $U\otimes(\chi_{a_0,1}\circ\det)$, with the following choices.

| $d$ | $p$ | $q$ | $a_0$ | Number including the $2^d$ extensions |
|---|---|---|---|---:|
| 0 | 1 | 1 | 0,1,2,3 | 4 |
| 1 | 1 | 1 | 0,1 | 4 |
| 1 | $u$ | 1 | 0,1 | 4 |
| 2 | 1 | 1 | 0 | 4 |
| 2 | 1 | $1+u$ | 0 | 4 |
| 2 | $u$ | 1 | 0,1 | 8 |

The raw determinant at $u$ is $\Lambda(g)^{-1}$ since $\pi^2=ug$. At $1+u$ and $1+u^3$ the determinant values are $(-1)^{a_0}\Lambda(1+u)$ and one. The latter field increment has degree six, greater than $r_0$. For calculation use binary series in $\pi$ modulo $\pi^{r_0+1}$, solving $u=\pi^2/g$ by iteration. In the strict character the value at $1+\pi^i$ for $i>d$ is the sign of the coefficient of $u^{d+1}$ in $\operatorname{tr}\pi^{i+1}$. Compute these traces by the recurrence from the quadratic polynomial, starting with $0,up$. Assign the values at $1+\pi^i$, $1\le i\le d$, among eighth roots with the relations $\Lambda(1+\pi^i)^2=\Lambda(1+\pi^{2i})$. Taking successive leading digits out of a unit gives its unique product with bit exponents, so these squaring relations and the strict character suffice. They leave exactly $2^d$ choices.

For each probe multiply $\chi_{a_0,1}\chi_{a,b}=\chi_{A,B'}$ and denote its break by $h$ with $h=0$ for the trivial product. Use the linearizer
$$
 \gamma=0,\ u^{-1},\ u^{-2},\ u^{-3}(1+(A\bmod 2)u)
             \quad\hbox{for }h=0,1,2,3
$$
respectively. This follows directly on units of depth strictly greater than $h/2$. With $M=B+\gamma$ the standard root is
$$
 k=\max(2d+1,2h),\qquad
 R=\psi(\operatorname{tr}B)\Lambda(M)^{-1}\chi_{A,B'}(\det M)^{-1}
       \begin{cases}\mathrm i^{-A},& h=2>d,\\1,&\text{otherwise}.\end{cases}     \tag{5}
$$
Indeed use the inverse strict trace character of $M$ on $1+\mathfrak P^{\lfloor k/2\rfloor+1}$ as test function in the Godement–Jacquet equation, with a normalized type coefficient twisted by the determinant character. The determinant contributions beyond the trace have valuation at least $h+1$, and trace increments are deeper than $h/2$. The direct integral is positive. Trace duality gives the transformed support $M+\mathfrak P^{-\lfloor k/2\rfloor}=M(1+\mathfrak P^{\lceil k/2\rceil})$. The inverse coefficient cancels the $B$ part on this entire group. The scalar trace of $\gamma$ is zero. In odd index all increments are strict. In even index $2h$ the remaining sum on $\mathfrak P^h/\mathfrak P^{h+1}$ has summands
$$
           \psi(\gamma\operatorname{tr}Z)\chi_{A,B'}(\det(1+Z))^{-1}.
$$
For odd $h$ we can lift the two bits off the diagonal. Their product has valuation $h$, so the sum is $1+1+1-1=2$. For $h=2$ the two diagonal bits lift as $u$ times binary diagonal entries and the sum is $(1+\mathrm i^{-A})^2$, of phase $\mathrm i^{-A}$ since $A$ is odd. This proves (5). For the evaluations use
$$
 \operatorname{tr}B=u^{-d}p,\qquad
 \det M=u^{-r_0}q+\gamma u^{-d}p+\gamma^2.
$$
Factor $M=u^{-h}(u^h\gamma+\pi u^{h-d-1})$ when $h>d$, and $M=u^{-d-1}\pi(1+\gamma u^d\pi/g)$ otherwise.

## 5. Finite equality, deductions and scope

Run `python -B workdirect/scalar_six.py` from the project directory. The [checker](scalar_six.py) constructs the two lists of quadratic inputs, evaluates (4)–(5) and the Tate sums, and **only then** opens the reference tables. The arithmetic calculation uses integer exponents modulo 192. It sums the quartic-residue contributions exactly in $\mathbf Z[z]/(z^4-z^2+1)$ with $z$ a primitive twelfth root. There is no floating-point recognition of phases.

The reference check uses the [split column](../swan-six-comparison.csv) for each normalized contact expression and the [unequal-level values](../swan-six-unequal.csv). It checks that all the [centered expansions](../swan-six-centered.csv) satisfy those normalized split equations, the standard fourth-power constraint, the two smaller cubic values, the quadratic value and the upper line value. It also checks the square giving $B$ and includes $C$ in the comparison. The column `arithmetic_48` is unused. The 504 distinct arithmetic tuples agree as a multiset with the centered tuples. Grouping them by self-twist order and the sorted quartic pair Swans gives
$$
\begin{array}{c|c|r}
 1&(19,20,22,22)&32\\
 1&(21,21,22,22)&64\\
 1&(23,23,23,23)&128\\
 2&(18,20,22,22)&16\\
 2&(20,20,22,22)&24\\
 2&(22,22,22,22)&48\\
 2&(24,24,24,24)&192
\end{array}
$$
These numbers count centered lifts. Exhaustion follows even without a rank-eight classification. By [Henniart's numerical count, Theorem 1.3](https://www.numdam.org/article/ASENS_1988_4_21_4_497_0.pdf#page=3) the number of rank-two Swan-six families irreducible on inertia over $K$ is $2^5-2^2=28$. The rest are exactly the 70 regular quadratic inductions above. Equivalence under local Fourier transform preserves the unramified action. Our tuples are distinct, with $8$ lifts per family of the first kind and $4$ of the second. The rank-eight inverse transforms therefore exhaust all 504 centered entries. This recovers all $2,016$ quartic pair phases and Swan conductors together with the other tests, without a rank-eight correspondence.

For the 28 families of self-twist order one a separate check precedes opening any CSV. The function `split_one` builds the 224 centered rows directly from [SixGraph §§3–4](SixGraph.md), including the simultaneous choices of roots. Their multisets agree with the arithmetic rows. There are no repeated tuples on either side, so each assignment is unique. The centered unramified action on standard and pair factors has the same exponents by the conductor formula, hence uniqueness makes the match equivariant. This gives all lifts and all tests by the earlier reductions. It uses the analytic inputs specified there, including [S6p-lower-matrix](../S6p-lower-matrix.md) and [S6p-upper-matrix](../S6p-upper-matrix.md).

For the other 70 families the table check proves equality with the *reported split values*. For an actual pair-factor comparison one can use the corrected equal-level split calculations in [START-EQUAL](../START-EQUAL.md) and the unequal-level formulas, or apply unramified induction directly. The new proof replaces the arithmetic inductions, signs and simultaneous mixed-characteristic label choices in that layer. It gives an assignment by the actual measured factors and does not identify every raw arithmetic name in earlier drafts. The formulas above use no unproved matching of a rank-eight row against any particular test.

Finally [S7q-assembly §5](../S7q-assembly.md) invokes the separate drafts through Swan six. Its Fourier proof for Swan seven alone cannot establish all $291$ scalar families. One can use (1)–(3) for every positive layer, with transformed ranks $7,6,5,4,3,2,1$ respectively. For Swan seven the transform is a line, and (2) immediately gives [S7-reciprocity (1)](../S7-reciprocity.md) by strict twisting since the transformed test has slope at most three. The other layers require their own split and arithmetic comparisons.
