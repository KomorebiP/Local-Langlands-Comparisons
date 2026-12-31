# Seventy torsion-two families, the tests below level three quarters

Local argument for review · 30 December 2026

I use the **same assignment** as [S6p-upper-two §1](S6p-upper-two.md). Put $E/F$ unramified quadratic over the binary field, $k=\mathbf F_4$ and $\Psi(x)=(-1)^{\operatorname{Tr}_{k/\mathbf F_2}x}$. Additive characters are trace pullbacks of one of conductor ideal $\mathfrak p_F$. Let $X=\operatorname{Ind}_{E/F}A$ be a centered torsion-two row of rank eight and Swan six. Over $E$ take $\sigma=\operatorname{rec}_{4,E}^{-1}(A)$ by [Ueda Q, Theorem I.1](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf#page=5) and write its parameter and simple character as
$$
 K=E(u),\qquad u^4=t(1+[a]u+u^3),\qquad B=[c]u^{-3},\qquad
 \ell(x)=\theta(1+[x]u),\qquad c\in k^\times,\quad a,x\in k .
$$
I obtain all entries of [S6p-lower-matrix §1](S6p-lower-matrix.md), including the two signed cubic values, for these arithmetic families. In particular for $v=\pm i$ the arithmetic cubic test $L(v)$ of Swan two gives
$$
 \frac{W_F(X\otimes L(v))}{W_F(X)^3}
   =\ell(1)^{-1}v^{-\operatorname{Tr}((a+1)/c)}
     (-1)^{1+\operatorname{Tr}(a/c)+[a\ne0]+\operatorname{Tr}(a)}.      \tag{1}
$$
The trace in a power of $v$ is read as zero or one. Here $[a\ne0]$ denotes an indicator, while $[x]$ on a field element denotes the multiplicative lift. The new step in §§3–5 is to recover the quartic simple character after a tame cubic restriction using only rank-one and rank-two probes in Q. I do not assume a general quartic-by-cubic comparison.

## 1. The smaller tests except the cubic and $P_0$

Write $Y$ for the arithmetic test and $V=Y|_{W_E}$. By induction and cancellation of the unramified induction constants to multiples of four,
$$
 \frac{W_F(X\otimes Y)}{W_F(X)^m}
   =\frac{W_E(A\otimes V)}{W_E(A)^m},\qquad m=\dim Y .                \tag{2}
$$
All test determinants are unramified since their levels are below one. Normalize their value at $t$ to one. Restoring the unramified shifts gives the required multiplier $\det Y(t^6)$ by the exponent $6m$. The self-dual $P_0$ with determinant the unramified quadratic can also be used directly since this multiplier is then one.

For tame tests and Swan-one tests of ranks three and four the largest test break is strictly below $3/8$. Apply [Deligne–Henniart 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) to the test minus $m$ trivial lines, giving one. For $D,B_*,B_j$ the restriction $V$ consists of one or two quadratic terms of Swan one, so Q computes the right side of (2). The labels are respectively $1$, the two copies of $1$, and the two primitive cube roots. For the latter two tests there can also be residue and unramified twists.

For completeness the relevant scalar meeting of the two split types over $E$ is at $3/4$, with the test polynomial $Z^2-[d]/t$ of label $d$ for the dualized quadratic. See [S6p-lower-matrix §2](S6p-lower-matrix.md) and [Standard §2.1](Standard.md) for the index-one model. The test character on principal units is unaffected by the tame data. The large translation divided by $B^2$ is $1-([d]/t)B^{-2}$ of strict increment, contributing $\Psi(da/c)$ by the trace of $B^{-1}/t$. On the test side the strict trace vanishes by the even multiplicity of the leading square. The constant term of the quartic polynomial contributes the determinant of the test evaluated inversely there. In product this is one, since $\det V$ is trivial after normalization. All frame terms cancel against $W_E(A)^m$ or have an even multiplier and integral trace. Thus $D$ and every $B_j$ give $\Psi(a/c)$ and $B_*$ gives one.

## 2. The orthogonal quartic $P_0$

I work here over the equal-characteristic field with the families of [S6-two §§3–4](S6-two.md), transferring the finished equalities by [Dyadic §4](Dyadic.md). All the representations in the final identity have breaks strictly below one. Put $V=P_0|_{W_E}$, with determinant one, rank four, sole break $1/2$ and scalar last action by [R4-arithmetic §2](R4-arithmetic.md). I show $W_E(A\otimes V)/W_E(A)^4=1$.

For a monomial $A$ induced from $K_j/E$, include any tame twist in the inducing line $\beta$ of break two. The permutation break is $1/3$. Thus $V|_{W_{K_j}}$ has sole break one and scalar last action. The integral boundary calculation of [S6p-upper-one §1.1](S6p-upper-one.md) with $a=1$ gives
$$
 W_{K_j}(\beta\otimes V|_{W_{K_j}})=W_{K_j}(\beta)^4 .
$$
The determinant multiplier is one. Inducing in virtual dimension zero proves the claim.

For a tower $R_{r,e}$ including any tame twist, pass to $E(v_5)$ with $v_5^5=t$. The ratio becomes its fifth power. Indeed the tame permutation has unramified determinant, and numerator and denominator have the same dimension and pure break, so the determinant multipliers agree in the tame formula. The original ratio is a two-power root by [DH 4.2](https://publications.ias.edu/sites/default/files/Number43.pdf#page=20) on $V-4$ against $A$, since the determinant is trivial. It suffices to prove the ratio upstairs is one.

Upstairs $A$ is induced from a line on a totally ramified quartic of sole permutation break three. In the tower of S6-two §3 the projective translations are $\mathbf F_{16}$, with the tame action killed by this fifth root and Frobenius acting by fourth power. The subgroup $\mathbf F_4$ is maximal isotropic for the commutator, by vanishing of the polarization of the trace of $x^5$ on this subgroup. Its abelian preimage gives four lines permuted transitively by the translations, and the subgroup is Frobenius stable. Thus the line stabilizer gives the asserted field, with the jump of the translation quotient. On that field the inducing line has break $3+4(15/4-3)=6$. The test has largest break at most $5/2<3$ since its break after the tame step is below the permutation jump. Strict DH and the determinant one of the test give the equality there. Induce as before. This finishes the value one in (2) for $P_0$.

## 3. The simple character after a tame cubic step

Work now in either characteristic. Put $T=E(w_0)$ with $w_0^3=t$. This is cyclic of degree three. Write $A_T=A|_{W_T}$, irreducible by wild irreducibility and of break $9/4$. I claim the simple character of $\sigma_T=\operatorname{rec}_{4,T}^{-1}(A_T)$ is in the $T/E$-lift of the class of $\sigma$.

First, $\sigma_T$ has a Galois-fixed endo-class, since the arithmetic representation extends to $E$ and Q is equivariant for automorphisms by its characterizing identities. Its rank and Swan force a totally ramified quartic field with index nine. By [Bushnell–Henniart (2.3.3)–(2.3.5)](https://arxiv.org/pdf/1103.5316v2#page=17) it descends to a class over $E$. For any parameter field $K'$ of the latter, the simple components of $K'\otimes_E T$ correspond bijectively to the lifts and give their parameter fields. Since the lifts form one Galois orbit with a fixed point, this tensor product is a field. Thus $K'T/T$ is totally ramified quartic and so is $K'/E$. The level downstairs is $3/4$. By [S6-top §2](S6-top.md) take this parameter and character in the model above with as yet unknown $a',c',\ell'$.

Here is the precise field character used in lifting. For any such quartic $K'/E$ realize the character on $K'T$ over $E$ by the transfer to three staggered copies $K'w_0^j$, $j=0,1,2$, with the ideal filtration of $K'T$. The decomposition splits the filtration since the offsets are distinct modulo the value group of $K'$. Restricting to the $T$-linear order gives the lifted simple character by (2.3.2). On principal units of $K'$ the action before restriction is the cube of the original one by the diagonal transfer rule, and the units are still present after restriction. The lifted character on principal units of $K'T$ is invariant under $\operatorname{Gal}(K'T/K')$ since this group acts by $K'$-linear lattice automorphisms, preserving the transferred character by centralizer invariance. For the transfer and invariance rules see [R 16.1(ii)](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=87). Evaluating on the norm of a unit thus gives
$$
 \theta_T(z)^3=\theta'(N_{K'T/K'}z)^3 \quad(z\in U^1_{K'T}).
$$
Cubing is injective on two-power roots. Consequently the principal-unit character is the norm pullback. We can realize $\sigma_T$ with this lifted parameter by conjugacy of simple characters on the common order. Its center is $\det A\circ N_{T/E}$ by Q. Tame choices outside the principal units will be accounted for by that center.

### 3.1. The probes

To show the descended data coincide with $a,c,\ell$, use the following tests over $E$ and their actual restrictions to $T$. Let $E'/E$ be unramified of degree $m=1$ or $2$ and write $k'$ for its residue field. Choose $x\in k'^\times$ with $k(x)=k'$. Take a line $\chi$ on $E'$ with
$$
 \chi(1+s)=\psi_{E'}([x]^{-1}t^{-1}s),\qquad v_{E'}(s)\ge1 .
$$
Use $Y=\operatorname{Ind}_{E'/E}\chi$ and $Y_T=Y|_{W_T}$. Both are irreducible by the distinct leading digits, and the restriction is the corresponding induction from $TE'$ by disjointness. Their levels are one and three. On the higher line the same linearizing coefficient works on $1+\mathfrak p_{TE'}^2$ by tame pullback. Indeed the quadratic and cubic norm terms of increments of valuation two have $E'$-valuation at least two. Define
$$
 R=\operatorname{Tr}_{k'/k}x,\qquad
 N=\begin{cases}0&m=1,\\N_{k'/k}x&m=2,\end{cases}
 \qquad P_3=R^3+RN .
$$
In particular $P_3$ is the third power sum of the conjugate digits. For $m=2$, $R\ne0$.

At both base fields the dualized test companion has, in its unramified field of degree $m$, a parameter $D$ with
$$
 (tD)^{-1}\equiv -x\pmod{\mathfrak p}
$$
up to residue conjugacy, where the modulus is that of the current field. For a line this is the chosen coefficient. For degree two here is an argument using only the quadratic comparison. The parameter field is unramified of degree two since the unramified torsion is two and a scalar leading datum could be cancelled by a ground line twist, whereas the distinct arithmetic digits preclude such a drop. More explicitly a scalar class or a leading scalar parameter times $t^{-1}$ has a trace character on the top units cancelled by the determinant twist of the opposite scalar coefficient. The actual degree-two residue generator therefore gives a minimal parameter of index one or three. Its conjugate residues are determined by the standard tame-twist ratios after each additive change $D\mapsto D+[b]/t$, $b\in k$. Indeed these changes are obtained by line twisting on both sides, by [Bushnell–Henniart §7.4](https://arxiv.org/pdf/1510.01528v2#page=31). For each such twist the tame ratio is evaluation on the inverse leading norm. This follows on the line side by the Tate sum and induction and on the matrix side by the minimal odd-index Fourier formula, whose dual support is the parameter times its strict half group. The same argument applies to a nontrivial test residue character. Thus the values of the monic quadratic norm polynomial agree for all $b\in k$, forcing equality of polynomials. This proves the label assertion, with no choice of lower digits at index three.

### 3.2. Recovering all three pieces of data

Define the corrected ratio by
$$
 \mathcal F_E(x)=(\det A)(d_x)\,\frac{W_E(A\otimes Y)}{W_E(Y)^4},
 \qquad d_x=t^{-m}[N_{k'/k}x]^{-1},
$$
and use the same $d_x$ in $\mathcal F_T(x)$ with $A_T,Y_T$. These satisfy
$$
 \mathcal F_T(x)=\mathcal F_E(x)^3.                                \tag{3}
$$
Indeed the cyclic tame permutation has trivial determinant, so tame replacement of the permutation by three lines in the epsilon values and induction in dimension zero give the cube. The determinant correction cubes also.

For $R,N$ as above put
$$
 f_{a,c,\ell}(x)=\ell(cR)^{-1}\Psi\big(a(N+R^2)+cP_3\big).
$$
I claim the two matrix calculations supplied by Q are
$$
 \mathcal F_E(x)= f_{a,c,\ell}(x),\qquad
 \mathcal F_T(x)= f_{a',c',\ell'}(x)^3.                           \tag{4}
$$

Here are details, writing $B,a,c,\ell$ for the current model over $E$ in either calculation. Use [R (7.4), (7.9), (7.12)–(7.13)](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=38) in the scalar meeting as in [S6p-upper-matrix §1](S6p-upper-matrix.md). The cut is $y=1$ or $3$ with powers weights multiples of $y$ and hence weak equal to strict. The graded relations are nilpotent and invertible, so the graph cancellation is exact. Compare with the rank-four nilpotent companion of a depth-zero entry with trivial center, giving $W(Y)^4$ by tame replacement. The only factors left are the inverse action of $P_D(B)$, the direct dual-test action of $P_B(D)/D^4$ and the monic frame. Polynomial translations are read on initial spaces by (7.4). The constant term of $P_D$ is $d_x$ times a principal unit, so the center contribution cancels by definition of $\mathcal F$. The nilpotent comparison after dividing by this constant has trivial initial action by [R 18.18(ii)](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=128).

**Forward value.** First work at $E$. The forward unit through the third quartic digit is
$$
 1+[R]tB+[N]t^2B^2.
$$
The coefficient residues suffice since an error divisible by the ground prime adds four quartic steps. Its character is
$$
 \ell(cR)\Psi(c^2a^2R+aN).
$$
Use $tB=[c]u/(1+[a]u+u^3)$, the second unit sign $\Psi(caz)$ on $1+[z]u^2$, and triviality on the third digit. These are the same strict trace formulas as in [S6p-lower-matrix §4](S6p-lower-matrix.md).

At $T$ one must check the possible two extra coefficient digits in its prime $w_0$. The forward unit differs from the displayed one by terms $t^jB^j w_0 b_j$ for $j=1,2$ with $b_j\in O_T$. In valuations on the quartic $K'$ normalized to integer steps these have order at least $j+4/3$. On dividing by the displayed unit, the trace of the correction increment from $K'T$ to $K'$ has order at least five since $\operatorname{Tr}_{T/E}(w_0O_T)\subseteq tO_E$. All higher elementary norm terms have order at least $2(1+4/3)>3$. Thus the quotient norm is invisible on the quartic simple character. The displayed unit itself has norm its cube. The principal-unit rule of §3 gives the cube of the forward character with the primed data.

**Reverse value.** Write $P_B(Z)=Z^4+\sum q_j Z^{4-j}$. The coefficients are integral at $j=1$ and have valuations at least $-(j-1)$ over $E$ for $j=2,3,4$. The respective residues after scaling by $t^{j-1}$ are
$$
 c^2a^2,\qquad a,\qquad c.
$$
Indeed these follow by reversing the polynomial for $B^{-1}$ using the elementary sums in S6p-lower-matrix §4 and $\overline{t^3 q_4}=c^4=c$. Consequently $P_B(D)D^{-4}$ has increment of shift at least $y$ in the test order. The strict test character reads $\sum q_j\operatorname{tr}D^{1-j}$. The first term cancels the monic-frame contribution. The others at $E$ give
$$
 \Psi(c^2a^2 R + aR^2+cP_3).
$$
The conjugate inverse leading eigenvalues give the three power sums even in the quadratic case. At $T$ the same computation gives the cube of this sign with the primed coefficients, since each residue is unchanged by lower digits and the trace additive character has the factor three on ground residues. Combining with the inverse forward value proves (4).

The values of $f$ are fourth roots, so (3)–(4) imply equality of the two functions before cubing. For $m=2$ compare with the line at $R$,
$$
 \frac{f_{a,c,\ell}(x)}{f_{a,c,\ell}(R)}
   =\Psi((a+cR)N).                                                 \tag{5}
$$
For each $R\in k^\times$ the possible $N$ are exactly the two elements with $\operatorname{Tr}_{k/\mathbf F_2}(N/R^2)=1$ by the quadratic irreducibility criterion. These two distinct nonzero elements span $k$ over $\mathbf F_2$. Hence (5) determines $a+cR$ for all nonzero $R$. This determines $a,c$, then the line probes recover every $\ell(cR)$. It follows that $a'=a$, $c'=c$, $\ell'=\ell$. The strict character and first unit values specify the full quartic simple character, proving §3's claim.

The finite check [S6pm_probes.py](S6pm_probes.py) obtains 48 distinct vectors of cubed values for the 48 quartic labels. Each vector comprises three line values and the six quadratic values.

## 4. The cubic test becomes a line

Let $\beta$ on $F(w_0)$ have $\beta(w_0)=-1$, $\beta(1+w_0)=v$ and $\beta(1+w_0^2)=-1$, of conductor three. The test is its induction $L(v)$ by [S5-arith §1](S5-arith.md). Put $\beta_T=\beta\circ N_{T/F(w_0)}$. Then the right side of (2) equals
$$
 \frac{W_T(A_T\otimes\beta_T)}{W_T(A_T)} .
$$
In fact the restricted cubic is induced from $\beta_T$, and the trivial inducing line gives three copies in the epsilon calculation by the cyclic tame permutation of determinant one. The induction constants cancel on the quotient.

By §3 and Q over $T$ we can now use the quartic parameter $B$ and the norm pullback of $\theta$. The dualized line has parameter $D=-w_0^{-2}$ since its second unit digit is the trace sign. The meeting is at $9/4$, with all rectangular increments on the quarter grid and no weak equality at $9/8$. As in S6p-lower-matrix §2 the comparison with the trivial line leaves only
$$
 \theta_T(1+w_0^{-2}B^{-1})^{-1}\,
 \beta_T\big(P_B(-w_0^{-2})/P_B(0)\big)^{-1}.
$$
The trace of the dual line parameter gives no extra frame term since it is multiplied by four. The constant $P_B(0)$ contributes trivially since $\beta_T$ is trivial on residue lifts and on $t$, and ground principal units have shift at least three. The central sign on $-1$ is trivial as well. The use of a nonzero scalar for the lower line in the powers frame is the determinant twist of the trivial line, with the strict character given by this parameter.

The first unit has norm $1+t^{-2}B^{-3}$ from $KT$ to $K$, by multiplying its three conjugates. Thus the first factor is $\ell(1)^{-1}$. Write the second argument through $w_0^2$ using the elementary sums of $B^{-1}$ over $E$ as in S6p-lower-matrix §4. It is
$$
 1+\frac{a+1}{c}w_0+\frac{a^2}{c^2}w_0^2 \pmod{w_0^3},
$$
where the coefficients denote residues. Its norm to $F(w_0)$ consequently has first two digits
$$
 g=\operatorname{Tr}((a+1)/c),\qquad
 h=\operatorname{Tr}(a/c)+N_{k/\mathbf F_2}((a+1)/c)
   =\operatorname{Tr}(a/c)+1+[a\ne0]+\operatorname{Tr}(a).
$$
The inverse character is $v^{-g}(-1)^h$. This proves (1) without choosing a transfer of the cubic test at any level above the length-one range. The high-level probes were used over each actual field via Q.

## 5. Scope

These calculations match every test of rank at most four and level below $3/4$ on all 70 families chosen in S6p-upper-two §1, with the same centered lifts. For repeated rows the fixed quartic lifts have $\ell(1)=(-1)^a$, so no additional choice between the two fixed lifts in a binary group enters the result. Together with the split computations the quadratic, cubic and character probes separate all 48 nonbinary-leading inertial classes. The four equal-level quartic phases still require their own comparison.
