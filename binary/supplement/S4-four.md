# The 54 orbits with four unramified self-twists

Research argument for review · 30 December 2026

Let $F$ have residue field $\mathbf F_2$, $E/F$ be unramified of degree four, $k=\mathbf F_{16}$, $t$ a uniformizer and $\psi$ of conductor ideal $\mathfrak p$. I use trace pullbacks and write $\Psi(x)=(-1)^{\operatorname{Tr}_{k/2}(x)}$. A bracket denotes a multiplicative residue lift. All pairings below are ordinary tensors or ordinary Rankin–Selberg pairs. I put a dual in the second matrix slot when applying [Ueda R, §7](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=40). I use R, Theorem A for $k_{\rm R}=1$ and [Q, Theorem I.1](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf#page=5) over both fields, with the rank-two inputs of [Through-seven](Through-seven.md).

**Claim for review.** The assignment below gives all 108 centered entries of rank eight, Swan four and torsion four, with their pair comparisons against *every* irreducible test through rank four. The principal issue is to descend the actual phases. The rank-eight map is not used to identify any test over $E$.

## 1. Construction

Use orbits of $(a,\xi)$ with $a\in k^\times$ and $\xi$ a character of $k^\times$, of simultaneous Frobenius period four. Choose $b^2=\xi(a)$. Take $D_a$ of rank two, determinant one, Swan one, tame twisting element $t/[a]$ and root one over $E$ as in [Dyadic](Dyadic.md). Let $\theta$ be the unique residue character with $\theta^2=\xi$, extended trivially on $t$. Set
$$
 A=D_a\theta\nu,\qquad \nu(t)=\theta(a)/b,\qquad X=\operatorname{Ind}_{E/F} A.
$$
Here $\nu$ is unramified of order at most two. Thus $\det A(t)=1$ and $W(X)=W_E(A)=b^{-1}$. The unramified induction constant is raised to an even power. The rank-two classification and the inertia orbit argument of [Standard §2](Standard.md) give exactly these rows. There are three orbits with $a=1$, six with $a$ of degree two, and 45 with $a$ of degree four. Indeed the character period must be four in the first two cases. The two choices of $b$ differ by the nontrivial normalized shift modulo the four self-twists.

On the matrix side use the period-two construction of Standard §2.1 with two blocks of size four. The index-one parameter before separability adjustment is $\beta$ with $\beta^2=t^{-1}[a]$, acting on the residue blocks by multiplication. The field degree is $2f$ for $f=[\mathbf F_2(a):\mathbf F_2]$, and the multiplicity is $4/f$. One can use the separable parameter with equation $Z^2-Z-[a]/t=0$ as in Standard. Use the finite cuspidal of $\mathrm{GL}_{4/f}(\mathbf F_{2^f})$ of Green label $\xi$ and scalar $b$ on $\beta$. Regularity is the simultaneous period condition. The proof of Standard applies with the same two blocks, including the triviality on elementary matrices for the compact extension, now in sizes one, two or four. The Fourier support is $\beta(1+\mathfrak P)$ and $\operatorname{tr}\beta=0$, giving $W=b^{-1}$. These types are distinct modulo precisely the given conjugacy and lift rules.

For $f<4$ this is also the repeated construction of [Quartic-pairs §1](Quartic-pairs.md). Take one copy induced from the determinant-one rank-two line over the unramified field of degree $f$. Its finite label is trivial, by the rank-two classification or Standard for $f=2$. In the latter case use the label with residue determinant one upstairs. The residual twist upstairs on the larger line is $\theta$, since restricting the smaller determinant-one line changes only an unramified sign. The finite prescription of [R (21.1)](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=153) is therefore $\theta^2=\xi$. For the extension scalar, the disjoint replacement of R 18.17–19 against the trivial test gives the correct standard root from the one-copy comparisons, fixing $b$ uniquely. In this invocation only the degree-two or degree-four one-copy matches and their tame variants are needed. Consequently I can use the common-orbit comparison there for $f=1,2$ since the wild degree is two. In the case $f=1$ the same reference already gives every disjoint test in the required range.

Here and below the rules commute with transport and duality. In fact a change of uniformizer over $F$ has unit part one in the residue field. In changing the additive character by a unit, the standard value is unchanged by the central character. The residue action on the compact type is unchanged, and duality inverts the character and the standard root. A shift $z$ on a prime multiplies $W$ by $z^4$, as required.

## 2. Conductors and equal levels

Use the tests $D,B_*,B_i,P$ of [S4-two](S4-two.md). For $P$ take the orthogonal normalization before centering. Write $s$ for the pair Swan. Add $8r$ for the conductor at test rank $r$. Euler factors are one, and unramified shifts act with exponent $s$.

| $f$ | Orbits | $D$ | $B_*$ | each $B_i$ | $P$ |
|---:|---:|---:|---:|---:|---:|
| 1 | 3 | 4 | 8 | 16 | 12 |
| 2 | 6 | 8 | 16 | 12 | 16 |
| 4 | 45 | 8 | 16 | 16 | 16 |

Arithmetically pass to $E$ and multiply the upper Swan by four. Against a rank-two factor of label $d$ the upper Swan is one if $a=d$, two otherwise. Against $P_E$ it is three if $a=1$, four otherwise, by [R4-arithmetic §5](R4-arithmetic.md). The matrix computation uses the structure functions of [S4-two §2](S4-two.md). The first two classes have respectively the classes of $D$ and $B_i$, of values $1/4$ and $3/8$ at zero. The latter is at distance $1/2$ from $P$ and the former at distance $1/4$ from $P$. In degree eight the index-one class has slope $1/8$ through $1/2$, so cannot coincide with any of the smaller structure functions on a final subinterval below $1/2$. This proves the table.

### 2.1. Products of index-one lines

Common classes are covered by §1. For disjoint classes with both entries of index one, pass to $E$ arithmetically. Write the smaller entry on restriction as rank-two factors with labels $d_j$ and residue determinants $\xi_j$ over $k$. The centered answer is
$$
 \prod_j \xi(a+d_j)^{-1}\xi_j(a+d_j)^{-1}. \tag{1}
$$
In this formula the smaller representative has determinant one on $t$ before restriction, with its inducing factor centered on $t$ too. The lifted residue determinant is the norm pullback of the original one, with the appropriate conjugation. Upper prime signs disappear since the tensor Swan is two per pair. Use the upper rank-two pair theorem with the following same matrix calculation there.

At the scalar meeting $1/2$ both powers frames have shifts in $\frac12\mathbf Z$. Thus the weak and strict groups at $1/4$ coincide. As in [S3-shallow §3](S3-shallow.md) the trace characters cancel the graph term of (7.13), and it remains to read the two field translations. This cancellation uses the terminal strict characters. The polynomial translations can be read back on the inducing spaces by R pp. 38–39. For repetitions use R 18.18–19 first to replace by one-copy entries with the same product of simultaneous scalars.

For the full lines take the products of $Z^2-Z-[a_i]/t$ over their conjugate labels, and the analogous second polynomial, with the linear term allowed either sign under duality. Evaluating a second quadratic on the first field gives $t^{-1}([a_i]-[d_j])$ times one plus an increment of shift at least $1/2$. In a product over $j$ the first-order term of this increment is a residue multiple of $t\beta$. Its strict character is one since $t\operatorname{tr}(\beta^2)$ over the unramified subfield has residue zero. The same holds on the other side. The monic frame terms vanish by the even ranks and integral traces. The central sign is one. Thus the translations give exactly the two products of finite evaluations in (1), with the dual in the second slot giving the indicated inverse. For a smaller full slot of degree $2g$ with inducing residue determinant $\xi_0$ the evaluation is $\xi_0(\prod_{i=0}^3(a^{2^i}+d))^{-1}$, counting repeats. Grouping these four factors by the embeddings of its residue field gives precisely the norms in the $\xi_j$ terms. In a replacement, factors from the prime powers multiply to one by centering and the simultaneous scalar rule. For example when $f=2$ the two one-copy first entries evaluate the same residue product in $\mathbf F_4$, with product of their characters equal to $\xi$ restricted there. This also explains why the same expression applies over $E$ with one quadratic at a time.

### 2.2. The disjoint test $P$

For $a\ne1$ I obtain
$$
 W(X\times P)=\xi(1+a)^{-2}\Psi(1/(1+a)). \tag{2}
$$
Here are details of a digit which matters even when the characteristic polynomial on grades is a square.

Work first with the matrix partner of $P$ over $F$, or of $P|_E$ over $E$. The latter is still irreducible on wild inertia by [R4-arithmetic §2](R4-arithmetic.md). By Q and the rank-two detector its totally ramified quartic parameter $Y$ has predecessor label one. Use the dualized partner in this slot. Put $h=tY^2-1$. If $\varpi$ is a field uniformizer, scale its leading coefficient so that $\varpi^4/t$ has residue one. Write
$$
 \varpi^4/t\equiv1+\alpha\varpi\bmod\varpi^2,\quad
 Y\equiv\varpi^{-2}\bmod\varpi^{-1}O_K,\quad
 h\equiv\alpha\varpi\bmod\varpi^2.
$$
The last two follow from the label and residue characteristic. Here $\alpha\ne0$. Indeed write $\delta$ for cyclic translation of the four powers basis, $\delta^4=t$. If $\alpha=0$, then $Y=\delta^{-2}+[-1,x]$ modulo shift zero, where $[-1,x]e_i=x_i e_{i-1}$ in chain coordinates. Vanishing of the grade one of $h$ says $x_i=x_{i-2}$. A change of basis by $1+[1,z]$ removes this digit, since the image of $z_i\mapsto z_i+z_{i-2}$ consists of precisely these periodic vectors. The projection onto the even coordinates would then commute with $Y$ modulo shift zero without being scalar on grades. This contradicts critical integer $-1$ by the defining commutator criterion, as in [S4-types §2](S4-types.md).

In the inducing representation the field unit $1+[z]h$ acts by
$$
 \Psi_{\rm res}(\alpha^2 z), \tag{3}
$$
where $\Psi_{\rm res}$ is the absolute residue sign in the field of calculation. To see this, the multiplication rule of [Eight-matrix §1](Eight-matrix.md) at period four is unchanged with the absolute trace on all digits. The even and odd constant-on-parity vectors are in the radical and act by scalars. The two characters on them are equal because the field prime acts as $\delta$ times a principal chain unit. Thus the constant vector has trivial action, including the cocycle since the two cross terms sum to zero. This removes the shift-one action for $1+[z]h$. In shift two a constant vector contributes zero trace. The only additional digit is the wrap in multiplication by $\varpi$ at the last basis vector, namely $\alpha$ in shift two, multiplied by $z\alpha$. Higher digits act trivially. This proves (3). Products with two factors $h$ in shift two likewise have trivial action.

For a single rank-two first slot of label $a\ne1$ over $E$, the translation on that slot is the quartic polynomial of $Y$ evaluated at the quadratic. Its leading unit after removing $t^{-2}$ is $(a+1)^2$. As in §2.1 the shift-$1/2$ correction is a multiple of the odd power of the quadratic generator and gives trace zero in the residue field. On the quartic slot the translation is $Y^2\pm Y-[a]/t$. Divide by $(1-[a])/t$. The extra $tY$ term has shift two in the quartic chain and gives zero trace since $tY^2$ has residue one of multiplicity four. What remains acts by (3) with $z=1/(1+a)$. The center of $P|_E$ is trivial. This gives (2) upstairs with $\alpha^2$ still in the sign. Frobenius invariance of the test and its factors for **every** label $a\ne0,1$, taking $\xi=1$, forces $\alpha^2$ to be fixed under squaring. Indeed the inputs $1/(1+a)$ span $k$ over $\mathbf F_2$, so trace duality applies. Thus $\alpha^2=1$.

Downstairs the same computation multiplies the quadratic translations on the quartic slot over all four conjugates of $a$. The shift-one coefficients sum to $\operatorname{Tr}_{k/2}(1/(1+a))$, and all products in shift two give zero as above. The central factor from the four removed primes is one. On the first slot the finite evaluation is $\xi(1+a)^{-2}$. For $f=2$ one can also apply disjoint replacement first, with two quadratic conjugates per copy. This proves (2) on the matrix side. On the arithmetic side it is precisely what Q gives upstairs against $A$ by unramified induction. No assertion about base change of the quartic type was needed.

## 3. Tests of other levels

Write $L$ for a test of rank $r\le4$, Swan $w$ and level $y=w/r$. At unequal levels $s=\max(4r,8w)$. The comparison is as follows. For Swan-one tests take determinant and root one. For the cubic Swan-two test use [§4](#4-the-cubic-at-level-two-thirds) below.

| Test | Central value |
|---|---|
| Tame | $W(X)^r\det L(t^4)$ |
| $D_4$ | $W(X)^4$ |
| $D_3$ | $W(X)^3\Psi(1/a)$ |
| $y=2/3$ | $W(L)^8 \beta(1+w_0)^{-A_1}(-1)^{A_2}$ |
| $y=3/4$ or $1$ | $W(L)^8\Psi(a R_L)$ |
| $y>1$ | $W(L)^8$ |

Here $A_1,A_2\in\{0,1\}$ are the first two elementary symmetric sums of $a,a^2,a^4,a^8$. For the fourth row $w_0^3=t$ and $\beta$ is the inducing character. For the fifth row
$$
 R_L=\overline{\operatorname{tr}(D^{-1})/t}
$$
in the dualized test companion $D$ of [Separated](Separated.md), counting multiplicity. This residue is defined by the valuation bound on the linear coefficient divided by the constant coefficient.

For a tame test use the replacement of [Binary-two §2](Binary-two.md). In every other row the arithmetic computation reduces to **the same split calculation with a rank-two first entry over $E$**, by induction and the supplied lower theorems there. The corresponding test is $L|_E$, whose constituents have degree at most four. For deeper tests the baseline is $W_E(L|_E)^2=W_F(L)^8$ by the product over the four unramified twists and the square of the induction sign. The upper first center is $\xi$, trivial on $t$. In replacing the shallow row by the principal reference, a tame central factor on the constant term of the deeper polynomial makes no change in the product. Its leading unit over all test constituents is fixed by Frobenius, hence one. Equivalently evaluate the tame center by [Deligne–Henniart 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) against the whole restricted test, whose twisting element is Frobenius fixed modulo principal units. The same leading-unit assertion in the split calculation follows by the lower comparisons against tame characters. This deals with nontrivial upper centers.

**Swan one.** The tests stay irreducible over $E$ and the affine labels remain one by Frobenius invariance. Their determinant is trivial. At the meeting $1/2$ strict equals weak. Use the translations as in §2 with a smaller parameter $H$ of polynomial $Z^r-Z-1/t$. Write $B$ for the large companion of size $n=8$ or $2$ and $P_B=\sum d_i Z^i$. On $B$ the difference of $P_H(B)/B^r$ from one has shift $>1/2$ except for $-t^{-1}B^{-3}$ at $r=3$. Its trace character is trivial since $\operatorname{tr}(B^{-2})/t$ has zero residue, by the double multiplicities. On $H$, the terms of $P_B(H)/d_0$ have shifts at least $\lceil i/2\rceil-i/r$. Only $i=2,r=3$ can contribute. Its phase is the residue sign of $d_2/(td_0)$ by the trace of $H^3$. This is the trace of $1/a$ downstairs and $1/a$ upstairs. The constant acts through the trivial test center. Frame factors with the subleading coefficient of $P_B$ are the same as in $r$ standard evaluations. These give the claimed two values. In the repeated case one may always use the repeated integral of R 18.18 or disjoint replacement with product of the central actions.

**Levels $3/4$ and above.** Apply [Four-revisited §2](Four-revisited.md) in the notation of Separated, with $b=1/2$. For $y\ge3/4$ one has $(j-1/2)y>\lfloor j/2\rfloor$ for every $j\ge1$, and $(j-1)y>\lfloor j/2\rfloor$ for $j\ge3$. For $1\le i\le4$, $\lceil iy\rceil-i/2\ge1/2$, with equality possible only at $i=1$. Thus the forward correction is trivial by integrality of $\operatorname{tr}(B^2)$. The sole reverse correction after the frame cancellation is the residue sign of $\overline{t a_2}R_L$, with $a_2$ the second coefficient of the shallow polynomial. At $y=3/4$ the increment of index two has shift at least $1/2>y/2$, and its square has shift at least $1>y$, so the linear evaluation applies. The correction vanishes at $y>1$. The leading polynomial gives $\overline{t a_2}=A_1$ downstairs and $a$ upstairs. To conclude I verify the equality of $R_L$ with the sum of its upper versions.

* At level one this is the sum of inverse leading eigenvalues with multiplicities. In ranks two and four a torsion number smaller than the rank gives zero, since the residue degree divides that number and every multiplicity is even. This remains true over $E$ since each inertia constituent has even dimension and is totally ramified in the sense of torsion one. In rank three of torsion one the leading eigenvalue is scalar and equals one downstairs and upstairs by Frobenius invariance. In all ranks with torsion equal to rank the parameter is induced from a line over an unramified field. Its leading eigenvalues are the conjugates of the leading character digit. This follows for ranks through three from the endo-class construction of R §§13, 17 and 21 applied to wild degree one, and for rank four from Q (1.1.3) as in [Through-seven §2](Through-seven.md). The parameter digit of a line is its coefficient on $1+tO$ for the fixed trace character. Norm pullback through an unramified extension preserves this digit. Restriction just regroups these conjugates, with multiplicity, proving the assertion also in these cases.

* At level $3/4$ each quartic test restricts irreducibly to wild inertia, since four and three are coprime and tame inertia has odd order in the finite image. For a matrix parameter $D$ choose a field prime $\pi$ with $D=c\pi^{-3}$ for a ground unit $c$, by extracting a cube root on principal units. Write the polynomial of $\pi$ as $Z^4+b_3Z^3+b_2Z^2+b_1Z+b_0$. Then $R_L=0$ if and only if $b_1/t$ has zero residue by the third Newton sum. This is equivalent to $\operatorname{tr}(\pi^{-1})$ having zero residue. It is also equivalent to inertial self-duality here. Indeed the inducing character on $U_K^1 U^2$ has square on $1+[x]\pi$ equal to the absolute sign of $\overline{c\operatorname{tr}(\pi^{-1})}x^2$ by the strict formula, and its square on $U^2$ is one. Residue scalars act trivially since the center is unramified and the field totally ramified. Thus vanishing gives self-duality up to unramified twist.
  
  Conversely any intertwiner with the dual intertwines the identical strict characters on $U^2$. Trace duality on the intersection of the two lattices implies that the two translates of $D+\mathfrak P^{-1}$ intersect, since the dual of an intersection is the sum of the duals. Every element of this coset translates the complete chain by $-3$ and generates a totally ramified quartic by the relatively prime shift. Its stable chain up to translation is unique, since a power of it times a ground scalar generates a field uniformizer and all the lattices are fractional ideals. Thus the intertwiner normalizes the chain. Remove a field power to fix the indices. Commuting with $D$ modulo $\mathfrak P^{-1}$ forces the diagonal residue to be scalar by the cyclic shift by three. After removing this scalar the shift-one digit is a residue multiple of graded multiplication by $\pi$, since dividing that digit by graded multiplication by $\pi$ gives a commuting diagonal. This accounts for the wrap unit in the powers chain. Hence it belongs to $K^\times U^2$, so the two characters must agree on $U_K^1 U^2$. This proves the converse by trace duality.
  
  Under Q inertial self-duality is preserved. On the arithmetic side this property is unchanged on passage to $E$. Indeed it is equivalent to self-duality on wild inertia in this situation. An intertwining line there is Weil stable, and the resulting character has fourth power unramified by the unramified determinants. Its tame part must be trivial. Finally the residue upstairs is Frobenius fixed, since the test is and the split rank-two pair formula just proved reads out every trace pairing with $a\ne0$. Both residues are therefore binary, and the vanishing criterion identifies them.

## 4. The cubic at level two thirds

Take $K=F(w_0)$, $w_0^3=t$, and a cubic test of the form $L=\operatorname{Ind}_{K/F}\beta$, with $\beta(1+w_0)=\pm i$, $\beta(1+w_0^2)=-1$, $\beta(w_0)=-1$. In mixed characteristic the same models apply. The two generators still have the same relations modulo principal units of level three, and their restrictions to ground principal units are trivial. Over enlarged constants the three tame conjugates have distinct characters on the second digit. This proves irreducibility and distinguishes the two orbits as in [S3-fields §4](S3-fields.md). Over $E$ the inducing character is $\beta_E=\beta\circ N_{EK/K}$.

### Reading the field unit on the cubic type

Over either base the minimal index-two cubic type can be taken with parameter $B=w_0^{-2}$. Indeed on the three-step chain an invertible shift by minus two has a single invariant product of its three digits under diagonal conjugacy, the residue of $t^2 B^3$. The invariant is one by Frobenius, since the matched row is invariant. One can see uniqueness of the product directly by intertwining the last character on $U^2$ as in the quartic argument above. After scaling the basis the parameter agrees with $B$ modulo shift minus one. This is the same simple stratum at truncation one. For clarity one may also exhaust these rows at product one by the characters below. The Heisenberg type for $B$ on $U^1$ has scalar action $\ell$ on field principal units, equal on $1+w_0^2 O_K$ to the strict character. On $1+[x]w_0$ the character $\ell$ is determined by twist tests as follows.

Take a ground character $\chi$ of conductor two with linear coefficient $h$ of valuation $-1$, using $h^{-1}=t[x]$ for $x\ne0$. Normalize on residue units and $t$ by triviality. In the Godement–Jacquet integral on $U^2$ the twist has coefficient $h+B$ and dual support
$$
 h+B+\mathfrak P^{-1}=(h+B)U^2.
$$
Minors of degree at least two have valuation at least two. The additive trace cancels on $U^2$. On comparing to the principal reference of three trivial lines, the ratio to $W(\chi)^3$ is
$$
 \ell(1+[x]w_0)^{-1}\chi\big(N(1+[x]w_0)\big)^{-1}.
$$
Indeed $\operatorname{tr} B=0$, the scalar $h$ acts through the trivial center, and the field principal unit acts by a scalar on the inducing space.

On the arithmetic side compare to the permutation representation tensored with $\chi$. The denominator differs from $W(\chi)^3$ by the permutation determinant on $h^{-1}$ by strict tame twisting. This determinant is unramified quadratic or trivial. The two Tate sums upstairs have arguments $h+B$ and $h$, since $\beta$ (or $\beta_E$) is linearized on the square of the prime ideal by $B$. Averaging over the level-two units leaves only the unit class one modulo $w_0^2$ in each sum. This gives the same formula with $\beta$ in place of $\ell$, and a factor $\beta(h)^{-1}$ cancelling the permutation determinant by the induction determinant identity. Thus the lower comparison against characters identifies $\ell$ with the inducing character on these units. This calculation also justifies using the particular representative $B$ above. Any other parameter agreeing through the leading digit gives the same character on $U^2$. On $U^1/U^2$ its commutator radical is the field shift-one line for $B$, so the Heisenberg representation and its extension by the residue scalars and prime are precisely the choices for $B$ up to unramified twist.

### The comparison on the weak group

Put the shallow line itself first, with companion $H$, and the dual cubic second, with companion $D=-B$ in its powers model. Compare $H$ to the nilpotent reference $N$ of [Separated §2](Separated.md) with the same center. At $y=2/3$ the weak group includes shift $1/3$. On it the quotient of the shallow Whittaker functions is the character
$$
 1+V\longmapsto\psi(\operatorname{tr}((H-N)V)). \tag{4}
$$
Indeed factor into upper unitriangular and lower factors as in Separated §3. The lower part returns to the initial strict groups by the same inequalities on its entries. The difference $H-N$ has shift at least $-1/3$ at the terminal cut, with equality possible only from coefficient two. Thus products of two weak increments are invisible, and the upper factor pairs trivially with the last column. This proves (4) as an equality of functions after multiplication, even at zeros.

In R (7.13) this ordering keeps the graph fixed even when the shallow dimension is two. The graph sends each shallow power to the identical power of the cubic companion, independently of $H$. Formula (4) cancels the change of the graph character pointwise. The shallow forward translation is $P_D(H)$ divided by its constant term. Its nonconstant part has shift $1/2$ at the initial cut, but its character is trivial by integrality of $t^2\operatorname{tr}(H^4)$ with zero residue. Indeed the initial squares have multiplicity two. The same argument applies to the nilpotent reference. All these translations are norm units after scalar division through the terminal cut, as in Separated.

In the reverse translation write
$$
 P_H(D)D^{-n}=1+\sum a_jD^{-j}.
$$
The $j=1$ factor is strict and cancels the monic frame term. In fact $\operatorname{tr}D^0=3$. Only $j=2,4$ can contribute further, since $2j/3-\lfloor j/2\rfloor>2/3$ for the other $j>1$. Their increments are $[A_1]w_0,[A_2]w_0^2$ modulo $w_0^3$ downstairs, $[a]w_0,0$ upstairs. These are field units in the scalar radical of the cubic weak group, so their actions pass through every weak value in the integral. The unit in the denominator occurs inverted and on the dual, giving the **inverse** of the original cubic character in the final quotient. This proves the matrix formula in §3 and gives upstairs the correction
$$
 \beta_E(1+[a]w_0)^{-1}
 =\beta(1+A_1w_0+A_2w_0^2)^{-1}
 =\beta(1+w_0)^{-A_1}(-1)^{A_2}.
$$
The first equality uses the unramified norm modulo $w_0^3$. The upper comparison is in R, Theorem A at ranks two and three. Induction therefore identifies the arithmetic answer downstairs. This finishes the last unequal-level case.

## 5. Review boundary

The new steps depend on using the split calculations in R at the scalar cuts, including the repeated version and transport of evaluated translations. In §4 it is essential to fix the reverse graph before subtracting the characters. In §2.2 it is essential to retain the wrap term of the field uniformizer. I have used Q on the restrictions of the small tests and proved the needed invariants separately. The argument does not supply a general unramified base change theorem for supercuspidal types.
