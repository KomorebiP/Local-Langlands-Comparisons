# The 28 Swan-six families of torsion one on the split side

We compute the standard factor and all pair factors against supercuspidal tests of rank at most four, in both characteristics over any local field with binary residue field. We use the split representation theory and integral formulas in [Ueda, *Local constructions for the local Langlands correspondence for GLn, I. Reduction to prime-power degrees* (R)](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf). The page numbers below refer to the copy with SHA256 69abbf709659bd9c2b81b2a013d65ccb89d4ef07908a757790f0c817aab0f34a. We use neither a correspondence in rank eight nor a transfer of pair factors from that rank. We specify where the repeated-line argument of R enters.

Let $t$ be a uniformizer and $\psi$ a character with conductor ideal $(t)$, so $\psi$ on integral elements is the sign of the residue. We normalize $v(t)=1$. Our octic representation $\Pi$ has trivial central character. We write $W$ for its standard root, $Y$ for an ordinary test of rank $M$, $W(Y)$ for its standard root and $P_Y$ for the central pair root of $\Pi\times Y$. For levels below one we center $Y$ too. Indeed the center is unramified by the strict character formula on scalar units in $1+(t)$, and we can twist by an unramified character to make it one. Initially all representations are unitary. Above and at level one no centering of $Y$ is needed. We write $B,D$ for the monic companions of $\Pi,Y^\vee$ respectively, $F,P_D$ for their polynomials, and $a_B,a_D$ for the coefficients just below the leading ones. Repetitions in a polynomial are retained.

## 0. The precise integral input

All our pairs have disjoint endo-classes. For unequal levels this is immediate. For equal levels the common strict characters and relatively prime leading relations at the asserted contact are checked below, so R Lemma 7.2 applies. The Euler factors are one. R (7.5)–(7.6) or the conductor formula R (5.1) gives the pair Swan. With $T=P_D(B),\,S=F(D)$ and $L'$ the reduction of numbered powers from the first space to the second, the phase in R (7.9), (7.12)–(7.13) is the phase of
$$
 \frac{\psi(8a_D)\ell_X(\Pi(T^{-1})u)\ell_D(u')}
 {\displaystyle\psi(Ma_B)\int_{\mathfrak j_{XD}}
 \psi(-\operatorname{tr}((L'B-DL')v))\,
 \ell_X(\Pi(1+vL')u)\,
 \ell_D\big(Y^\vee(S^{-1})Y^\vee((1+L'v)^{-1})u'\big)\,dv}.
 \tag{A}
$$
Here $\ell_X,\ell_D$ are Whittaker forms and $u,u'$ the final projected vectors. The central sign is $\omega_{Y^\vee}(-1)^8=1$. The omitted modulus and volume factors are positive. Our $a_B$ is zero. The forward coefficient will be nonzero. R (7.9) then also ensures the denominator is nonzero. In using (A) we retain the whole weak rectangle, including its boundary.

For full lines the hypotheses are those of [R pp. 37–42](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=37). The translations commute with all successive projectors by the norm translation lemma, Lemma 7.1 and the projector argument. Each step from $i-1$ to $i$ has the identity
$$
 \ell\pi(us)w_i=\psi_\beta(u)\ell\pi(s)w_{i-1},
 \qquad u\in U\cap J_i,\quad s\in J_i\cap J_{i-1}
 \tag{B}
$$
with the fixed full multiplication $\beta$ in that slot, $U$ upper unitriangular in its monic frame, $J_i$ the weak group, and $w_i$ the projection to the strict character. This is R (7.4). In particular it retains the evaluation at the identity and at a polynomial translation, starting with the correspondingly translated vector. We use Lemma 7.3 for the initial row.

For unequal levels there may be multiplicity. Also §6 below uses a product of eight trivial lines as a reference. Here is the justification of (A)–(B) in these cases.

* For a line of coefficient $\beta$ repeated $h$ times take the cyclic module modulo $P_\beta^h$. Use a sufficiently small initial cut $\epsilon>0$ below all positive distances in the given pair, with $h\epsilon$ below every positive lattice gap, $2\epsilon<Q_\beta$, $h\epsilon<1/e_\beta$ and $\operatorname{den}(e_\beta\epsilon)>2h$. Here $e_\beta$ is the ramification index. We can choose a sufficiently large prime denominator for each individual comparison. [R Proposition 18.18(i)–(ii), pp. 125–128](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=125) gives the initial Whittaker row and the translation rule. For occurrence use the local construction on p. 130. In a maximal simple type take upper-copy fixed vectors of the Heisenberg factor. The upper integral field entries then act trivially there by R Lemma 16.6. In the finite cuspidal factor take the generic vector for the prescribed adjacent character (18.25). For the normalized product of trivial lines one takes a section on the lower parabolic times the strict group transforming on the right by its strict character. On the intersection the diagonal unit characters and lower shear character are trivial. This product is irreducible generic by the usual irreducibility criterion for unitary principal series of $\mathrm{GL}_8$. Thus the required strict space is nonzero in both cases.
* On this space a polynomial translation acts by simultaneous evaluation on the field line. The discrepancy is lower unitriangular in the strict group with trivial character by 18.18(ii). For a principal unit in the field this gives the product of the one-copy simple characters. This evaluation does **not** permit replacing the cyclic module by the semisimple action inside the graphs.
* [R pp. 128–129, Steps 4–5](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=128) prove the needed extension for a disjoint pair itself. At a change of cut the monic filtration uses the corresponding power of the initial relation. Coprimality persists for powers. The two translations stay norm translations back to the initial cut. Step 4 gives (B) and the support of the opposite rectangle by the norm identity, using multiplicativity for products of a single class. Step 5 gives the forward and reverse integrands including the full defect term. These steps are prior to the comparison in Step 6. Proposition 18.18(iii) would require equal classes in the slots being replaced and is not a justification for the comparison of §6. We never apply that assertion to different classes or use Proposition 18.19 to identify a split representation with arithmetic data.
* For a scalar leading term removed by twisting in the initial construction, the following gives the same terminal computation. Write $D=D_0+\delta$ in the coordinate of the centered polynomial variable and $Y^\vee=Y_0^\vee\otimes(\xi\circ\det)$, with $\xi(1+z)=\psi(\delta z)$ for $v(z)>y/2$ at the removed level $y$. The shifted powers flag is related by a monic upper unitriangular change. Run the path for $D_0$ and twist its strict characters by $\xi\circ\det$. The projectors are unchanged on the underlying space, (B) remains valid with the twisted action since the upper shear has determinant one, and the translations are the identical polynomial operators in the shifted variable. At the scalar endpoint $y$ the binomial change of powers is an isometry since $v(\delta)=-y$. For a strict increment $Z$ of shift $>y/2$, all determinant terms of order two and higher have valuation $>y$. This turns the terminal character into $\psi(\operatorname{tr}(DZ))$ as required for the graph argument. The weak action is left intact. This also covers the pure repeated scalar with nilpotent $D_0$. We use this restoration on the high test side, where the scalar level is the meeting. Lower nonzero test levels below one cannot arise by adding a positive scalar of that level.

Thus (A) is an evaluation of the actual pair factor from the split local input. The independent arithmetic comparison comes afterwards.

## 1. Coordinates

Shifts are measured in eighths, so $t$ has degree eight. Write
$$
       Z_a(X)=X^4-a t^{-2}X-t^{-3},\quad Z=Z_a,\quad A=X\bmod Z .
$$
For the ordinary test $Y$ we use the character $\lambda_D$ of its dual. For $D$ of polynomial $Z_{a'}$, put $y=tD$, $m=\lambda_D(1+y)$. In ordinary test order $R_0,R_1,C_+,C_-$ these $m$ are $1,-1,-\mathrm i,\mathrm i$ respectively. In particular $m^2=(-1)^{a'}$ and $\lambda_D(y)=W(Y)$ for the ordinary test $Y$. The character at the third quartic unit is one, and at $1+y^2$ it is $(-1)^{a'}$. Use $s=\lambda_A(1+tA)$ for the chosen predecessor. The quartic strict and weak groups in the field model agree. We use the monic coordinates throughout, including at $r=1$ where the coordinates in [S6r-one](../S6r-one.md) were different. We allow the purely inseparable predecessor at $a=0$ in characteristic two as in [R §6](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=25).

The four choices at $r=1$ use each of the four predecessors. At $r=3$ take $s=1$ or $-\mathrm i$ for $a=0$ or $1$. At $r=5$ take $a=0,s=1$. In the first two cases, when we need the other test in the same group, use $P_D=Z-t^{-1}X^2$ and perturb the predecessor character by the trace of $D-A$ on the common group. This exchanges the two characters because $\operatorname{tr}((D-A)tA)=1$. At $1+tD$ the value is again $s$ since the change of argument adds the strict trace sign once more. Indeed $D-A=t^{-1}e_2\ell$ has degree $-2$. On the quotient of the two arguments the strict trace is the residue of $t\operatorname{tr}(A(D-A))=1$, with all correction terms of positive degree. The perturbation is multiplicative on the whole common quartic group because two increments there have product of degree at least four. In particular $\lambda_D(y)=W(Y)$ still holds by the strict standard calculation with zero trace. Both quadratics $X^2$ here and all other monomials refer to the raw powers frame.

Write $B$ for the octic field companion of the indicated polynomial $F$. The choices are
$$
\begin{array}{c|c}
 r& F\\\hline
 1& Z^2-t^{-4}X\\
 3& Z^2-bt^{-1}X^2 Z-t^{-3}X^3\\
 5& Z^2-t^{-5}X(1+bt^3 Z+ctX).
\end{array}
$$
Here $b,c$ are bits. In the frame $f_0+Z f_1$ of quartic blocks the first weights are $0,-6,-12,-18$, with second offset $-18-r$. The nonzero initial term on the right in the relation for $Z^2$ has degree $-2(18+r)$ and the linear term in $Z$ is higher. The odd degree of $Z$ over the even grid gives a graded field. Ueda R, Proposition 6.8 and Lemma 6.9 give the full lines, with transferred predecessor and strict perturbation by $E=B-\operatorname{diag}(A,A)$. Explicitly $E_{00}=0$, $E_{10}=e_0\ell$, where $e_i=X^i$ and $\ell$ extracts the last coefficient. The top right block $E_{01}$ has degree $-r$, and $E_{11}$ has degree at least $-r+1$. This follows directly by multiplying the last powers column using $F$. Extension by the field principal units gives $1,2,4$ choices respectively, from the quotient by units of degree at least $(r+1)/2$.

Use $\theta$ for the simple character of $B$ and write $W$ for its centered standard root. We recall the two marked lines to specify both choices of vector. For an increment of degree three and source mask $h$, remove its trace from the action to obtain the operator $A(h)$ of [S6r-five §3](../S6r-five.md). This notation for the operator is distinct from the quartic $A$. Its product sign on $h,k$ is $(-1)^{\sum h_{i+3}k_i}$, from the degree-six crossed term. Periodic masks, constant on each source parity, act trivially after normalization. Their separate parities lift to the two quartic centralizer shears, on which the predecessor action is trivial and the perturbation is exactly the trace. The commutator radical is given by $h_{i+3}=h_{i-3}$. Thus the two parities modulo their constants pair perfectly. These six bits give the weak quotient, by the two cuts $r/2$ in the predecessor centralizer and $3$ outside it. The dimension is eight.

The upper shear fixed line is the Whittaker row, by the monic flag and R, Lemma 7.3. Take the lower fixed line as input vector. The lines have nonzero overlap $1/\sqrt8$, made positive by their phases, since the opposite fixed vector is the normalized average of the eight orthogonal translates. A field translation rotates masks, so it preserves both lines or exchanges them according to valuation parity. In either case its two scalars coincide by positivity of the overlap. They give a character $\eta$ with $\eta|_{U^1}=\theta$, $\eta(t)=1$ and $\eta(B^{-1})=W$. For the last assertion the standard integral on the fourth chain group leaves $\sum_h A(h)^{-1}$ times the action of $B^{-1}$. Its expectation on one fixed line is positive. The zero opposite component gives 16, its other periodic component gives the sum of the parity sign over all 16 masks, and all nonperiodic components have zero expectation. The trace of $B$ is zero. Thus translation on the initial vector has a nonzero forward coefficient of phase $\eta$ for either parity, as required for R (7.9).

More explicitly, for a degree-three increment $X$ with source symbols $h_i$ from grade $i$ to $i+3$ (indices modulo eight), put
$$
 A(h)=\psi(-\operatorname{tr}(BX))\,\Lambda(1+X),
$$
where $\Lambda$ is the inducing representation. The operator is independent of the lift by the strict trace formula on degree four and deeper increments. In a product the crossed increment has degree six. The leading action of $B$ by shift $-6$ is the unique nonzero binary map on every grade, so this crossed term gives the above sign. A single-parity constant mask lifts to a quartic field-linear shear. The transferred predecessor acts trivially on it and the linear perturbation contributes exactly the trace. The two parity constants together give no extra sign, since four sources occur. At a cut $r$ the centralizer grades have even diagonal shifts and odd off-diagonal shifts, and the strict and weak cut $r/2$ includes no boundary for odd $r$. At the preceding cut $3$ only the degree-three symbols modulo the two centralizer shear symbols remain. Returning to a sufficiently small initial positive cut adds only field principal units to both groups. This gives the asserted weak quotient.

For clarity the standard root calculation uses the inverse strict trace on $1+\mathfrak P^4$ in the Godement–Jacquet equation for the complete octic chain. Its Fourier support is $B+\mathfrak P^{-3}=B(1+\mathfrak P^3)$ by trace duality. Thus the remaining operator up to positive normalization and $\psi(\operatorname{tr}B)$ is $\sum_h A(h)^{-1}\Lambda(B^{-1})$. On the upper shear fixed vector, the only contributing opposite masks are zero and the full opposite parity by the perfect commutator pairing. Their contributions are $16$ and $\sum_o(-1)^{\sum_i o_i}=0$ respectively, with $o$ supported on the upper parity. Since $B^{-1}$ has even valuation, this proves the asserted standard identity. For the input vector on the lower line the forward evaluation against the upper row is $\eta(T)^{-1}/\sqrt8$ for even valuation of $T$, and $\eta(T)^{-1}$ for odd valuation. Both are nonzero.

## 2. A single graph calculation

Write $k$ for the contact in eighths. The table of possibilities is
$$
\begin{array}{c|c|c|c|c}
 r & P_D & k& \deg Q\text{ as block map} &\operatorname{Sw}\\ \hline
 1,3&Z&r&+\infty&18+r\\
 1,3&Z-t^{-1}X^2&\max(r,2)&k-2&18+k\\
 1,3&Z_{1-a}&4&0&22\\
 5&Z_{a'}&5&\ge1&23
\end{array}
$$
Here $L'=(1,Q)$, $Q=Z(D)$, by polynomial reduction. Indeed at the meeting the second offset is $-18-k$ and the test weights are the first four. The displacement has raw degree $-20,-22$ in the second and third rows respectively. At each meeting one initial relation is a power of the block variable and the other has nonzero constant. For $k=r$ the latter is the octic relation. For $k>r$ it is the quartic relation. For $k=1,2,3$ alignment on the strict group follows from the identical coefficient or the defining perturbation. For $k=4,5$ the strict group on the test has increments starting at degree four. Thus both characters there are their trace characters, regardless of first-unit choice. These facts verify the separation hypotheses of R Lemma 7.2 in every row. The quartic last-coefficient functional has shift $18/8$, so R (7.5)–(7.6) and the structure function at $k/8$ give Swan $8\cdot4(k/8+18/8)/4=18+k$. All central signs are trivial and both companions have trace zero.

For the upper rectangle in (7.13) write $v=(v_0,v_1)^t$. In each block the weak bound admits all symbols of degree at least three and the centralizer symbols of degree at least $k/2$. This is the weak recursion at the quartic predecessor and its previous scalar cut, R §6. In particular $v_0$ has degree at least two and $v_1$ has the parity of $k$. At $k=5$, $v_0$ starts at four. At $k=1$ the degree-one part of $v_1$ is a centralizer shear. At the even contacts $2,4$ both blocks start at two with independent periodic leading bits. These conditions on diagonal actions give the common quartic group $G$ with increments of degree at least four or degree two with periodic leading bit. In quartic units this is $U^1_{F[A]}(1+\mathfrak P_A^2)$ with $\mathfrak P_A$ the period-four chain radical. It is the same group for $A$ and $D$.

Set $p=v_0$, $b_1=Qv_1$, $b_2=v_1Q$. The upper, diagonal and lower factors of $1+vL'$ have upper and lower entries and diagonal blocks
$$
 f=pQ(1+b_2)^{-1},\qquad g=(1+b_2)^{-1}v_1,\qquad
 h_0=1+p-fv_1,\qquad h_1=1+b_2 .
$$
The key identity, with the order of the factors essential, is
$$
                    h_0(1+b_1)=1+p+b_1.                           \tag{6}
$$
Every diagonal block belongs to $G$. The upper shear contributes the Whittaker trace against $E_{10}$, since the block frame differs from numbered powers by a monic upper unitriangular change. For the lower triangular factors apply R (7.4) back to the initial cut. Indeed the lower block only gains degree, the diagonal degrees are unchanged and the lower bounds of the varying centralizer decrease. At the initial cut $g$ acts on the chosen lower fixed vector by the trace against $E_{01}$. This follows on centralizer shears by the perturbation rule, on degree three by the chosen fixed vector, and deeper by the strict character. These lower shears multiply additively. The diagonal acts by $\lambda_A(h_0)\lambda_A(h_1)$ times the perturbation trace of $E_{11}b_2$. For $r=5$ both increments start at four, as needed. For $r=1,3$ their degree-two periodic symbols are allowed in the strict group. On the test all increments lie in its quartic character group and its vectors on this path retain the same character line. Polynomial translations commute with the projectors, so the fixed translations are read on the initial spaces.

For an increment $z$ with $1+z\in G$ define
$$
 R_A(z)=\lambda_A(1+z)\psi(-\operatorname{tr}Az)
$$
and likewise $R_D(z)$. The graph in R (7.13) contributes $\psi(-\operatorname{tr}(BvL')+\operatorname{tr}(DL'v))$. After removing the fixed translations, its product with the two row evaluations, normalized by the positive overlap, is exactly
$$
 \psi\big(\operatorname{tr}(E_{10}(f-pQ)+E_{01}(g-v_1))\big)
 \frac{R_A(p+b_1)}{R_D(p+b_1)}
 \frac{R_A(b_2)}{R_A(b_1)}.                                      \tag{7}
$$
Indeed the diagonal perturbation cancels identically, and $\lambda_A(h_0)=\lambda_A(1+p+b_1)/\lambda_A(1+b_1)$ by (6). No approximation of a group character by a linear trace is made on its first digit.

At the meeting $\deg E_{10}=-k$, $\deg E_{01}\ge k-2r$. The $g-v_1$ term always disappears. For $k=r$ this follows from $Q=0$ at $r=1$, and from $\deg v_1\ge3$, $\deg b_2\ge4$ at $r=3,5$. For $k>r$ the difference has degree at least four, while $k-2r\ge-2$. The first term $f-pQ$ similarly disappears except at $k=4$. At $k=4$ it is enough to keep $-pQv_1Q$. If the two leading bits of $p,b_1$ are $x_0,x_1$, this contributes $(-1)^{x_0 x_1}$. Indeed the nonzero representatives of $p,Q,v_1$ on their leading grades are $tA,\ \pm t^{-2}A,\ t^3$, hence $pQv_1Q$ reduces to $A^3$ and $\operatorname{tr}(e_0\ell A^3)=1$.

The ratio $R_D(z)/R_A(z)$ depends only on the degree-two bit. On deeper increments both characters are strict and the trace is removed. On multiplying a first-digit representative by a deeper increment the crossed trace in the quotient vanishes since $\deg(D-A)\ge-4$. At $k=1,2,3$ this ratio is one, by equality or the defining perturbation of the quartic test. At $k=5$ no first digit occurs. The two arguments $b_1,b_2$ have the same leading bit when it can occur. If $Q\ne0$ they are conjugate by $Q$ which commutes with $D$ and belongs to the test field. Thus $R_D(b_2)=R_D(b_1)$ by field conjugation, and $R_A(b_2)=R_A(b_1)$ as well. For $Q=0$ this is immediate.

At $k=4$ the remaining value at the first digit is
$$
             \kappa=R_D(tA)/R_A(tA)=-m/s=s/m .
$$
In fact $\operatorname{tr}(tA^2)=\operatorname{tr}(tD^2)=0$. Comparing $tA$ with $tD$ in $R_D$ gives the crossed sign from $t^2\operatorname{tr}(D^2(D-A))$, whose residue is one since $D-A=\pm t^{-2}e_1\ell$. Higher crossed terms have positive degree. Finally $s^2/m^2=-1$. Thus the four equal-volume classes in (7) sum to
$$
   \sum_{x_0,x_1\in\mathbf F_2}(-1)^{x_0x_1}
          \kappa^{-(x_0+x_1\bmod2)}=2\kappa^{-1}.
$$
At every other cut (7) is identically one. In particular the reverse coefficient never vanishes. Taking the forward phase divided by the reverse phase gives the single formula
$$
 \boxed{P_Y=\eta(P_D(B))^{-1}\lambda_D(F(D))
                \begin{cases}s/m,& k=4,\\ 1,&k\ne4.\end{cases}}      \tag{8}
$$
Here $\lambda_D$ denotes the full extended quartic character. The second slot of R is dualized, so its use on the dual test gives the ordinary pair in (8).

## 3. Reading the four columns

Put $x=tB$ and $d=t^3Z(B)$. The residue calculations on positive increments through degree six are unchanged by changing signs, since $2$ has degree at least eight. Central scalars have character one. We spell out the translations to compare with the normalized split formulas used by [the arithmetic checker](../workdirect/scalar_six.py).

**Index one.** Here $d^2=tx$, with $\deg d=5$. Against the nearest test $P_D=Z$, the forward translation squared is $t^{-4}B$, and the reverse translation is $-t^{-4}D$. Thus $P_Y^2/W=W(Y)^2$.

Against $P_D=Z-t^{-1}X^2$, write $z=tB^{-2}Z(B)=d/x^2$. Removing the powers of the standard roots in (8) gives
$$
 \frac{P_Y}{W^2}=W(Y)^4\,
       \frac{\lambda_D(1-t^{-2}D^{-3})}{\theta(1-z)}.
$$
The numerator equals $\lambda_A(1-t^{-2}A^{-3})$. Indeed at the old argument the perturbation contributes $-1$ since $t^{-2}A^{-3}$ and $tA$ have the same leading digit. Changing to the new argument contributes another $-1$. In detail the first variation paired with $A$ gives the trace of $-3t^{-2}A^{-3}(D-A)$ by cyclicity. Its residue is one and all second variations and inverse-unit corrections have positive degree after pairing.

For the denominator use
$$
 z_0=\begin{pmatrix}0&t^{-3}A^{-1}\\ t A^{-2}&0\end{pmatrix}.
$$
Then $z-z_0$ has degree at least six. In fact $Z(B)$ sends the first block identically into the second and the second into the first by $t^{-4}A$ with carry $t^{-4}e_0\ell$ into the second. The carry and the replacement of $B$ by $\operatorname{diag}(A,A)$ in the inverse powers each gain five degrees. At $1-z_0$ the transferred determinant gives $\lambda_A(1-t^{-2}A^{-3})$, and the perturbation trace $2t^{-3}\ell(A^{-1}e_0)$ vanishes in residue. The strict correction has sign $-1$. Indeed
$$
 \operatorname{tr}(B(z-z_0))\equiv t\operatorname{tr}(B^{-1} Z(B))\equiv1
                       \pmod{\mathfrak p}.
$$
For the second congruence subtract the trace on the companion of $Z^2$, where the expression is zero by nilpotence and commutation. Nonnegative powers through three are unchanged. The inverse trace changes by $t^2$ from the linear and constant coefficients, and the multiplier is $-t^{-2}$. Thus $P_Y/W^2=-W(Y)^4$, as in the two Swan-20 rows of [S6r-one](../S6r-one.md).

On the opposite pair $t^3P_D(B)=d+(2a-1)x$, $t^6F(D)=y^2-ty$. The residual $d/x$ is of degree three with periodic symbol. Its strict trace is zero since $\operatorname{tr}(Bd/x)=t^2\operatorname{tr}(B^4)-8/t-a\operatorname{tr}B$, with residue zero by Newton's identity. The term $t/y$ has degree six and trivial action. Thus
$$
                       P_Y/W=W(Y)^2\,s/m .
$$
For $a=0$ this is $s W(Y)^{-2}$, because $m=W(Y)^4$ on $C_\pm$. For $a=1$ it is $s(-1)^i$ on $R_i$. The centered invariant satisfies $W^4=(-1)^a$. Indeed $\theta(1+x)=s^2$ by cancellation of the two signs on replacing $t\operatorname{diag}(A,A)$ by $tB$, and the degree-five correction $d$ in $t^3B^4$ has zero strict trace by Newton's identities. This proves all four comparisons for each predecessor.

**Index three.** Write $h=d/x$ and $L=\theta(1+h)$. Then $d^2=x^3+b x^2d$ and $h^2=x(1+b h)$. For the two tests in the same group, $P_D=Z-e t^{-1}X^2$, $e=0,1$, we have
$$
 t^3 P_D(B)=d-e x^2,\qquad t^6 F(D)=-y^3(1-e(1-b)y).
$$
Squaring the first phase at $e=0$ and dividing the two phases in (8) gives
$$
 \frac{P_{Y_0}^2}{W^3}=W(Y_0)^6L^{-b},\qquad
 \frac{P_{Y_1}}{P_{Y_0}}=
      \left(\frac{W(Y_1)}{W(Y_0)}\right)^3 s^{1-b} L^{2b-1}.
$$
Indeed $x^2/d=h/(1+b h)$. For the opposite tests
$$
 t^3 P_D(B)=d+(2a-1)x,\qquad
 t^6 F(D)=y^2(1-(1+(1-2a)b)y).
$$
Consequently $P_Y/W=L^{-1}m^{1-b}W(Y)^2 s/m$, which is [S6r-three (2)](../S6r-three.md). For the standard and field-unit values, $\theta(1+x)=s^2$ by the same two trace signs as before since $tE^2$ has positive degree. The periodic $d$ has trace sign $(-1)^{1+ab}$ and $dx$ has trivial sign. These follow by applying Newton recursion to $t^3B^5-B-atB^2$ and $t^4B^6-tB^2-at^2B^3$ respectively. Thus $I=W^4=(-1)^{1+a+ab}$ and $L^2=(-1)^{a(1-b)}I^{-b}$, with both choices occurring since $h$ is a prime.

**Index five.** Write $\rho=d$, a prime with $\rho^2=x(1+b\rho+cx)$. Here $t^3P_D(B)=\rho-a'x$ and $t^6F(D)=-y(1+(ba'+c-a')y)$. The field calculation of [S6r-five §5](../S6r-five.md) is unchanged. To reproduce it use $I=W^4=\theta(1+\rho)^{-1}$. The trace residues of $B\rho^i$ for $i=3,4,5,6$ are $b+c,b,1,0$ by Newton recursion, hence $I^4=(-1)^b$. Successive substitution in $x=\rho^2/(1+b\rho+cx)$ gives
$$
 \theta(1+b\rho+cx)^{-1}=I^{b+2c},\qquad
 \theta(1-x/\rho)^{-1}=I^{1-2b}(-1)^{bc}.
$$
Equivalently the respective sets of nonzero multiplicative digits in the factors $1+\rho^i$ modulo $\rho^7$ are
$$
 \begin{array}{c|c|c}
 (b,c)&1+b\rho+cx&1-x/\rho\\\hline
 (0,0)&\varnothing&1\\
 (0,1)&2,4,6&1,3,4,5,6\\
 (1,0)&1&1,2,4\\
 (1,1)&1,2,6&1,2,3,4,5
 \end{array}.
$$
For the four tests this yields
$$
 \frac{P_{R_0}^2}{W}=I^{b+2c},\qquad
 \frac{P_{R_1}}{P_{R_0}}=(-1)^c,\qquad
 \frac{P_{C_\pm}}{P_{R_0}}=W(C_\pm)m^{(1+b+c\bmod 2)}I^{1-2b}(-1)^{bc}.
$$
The four extensions at fixed $b,c$ have distinct $I$ since $1+\rho$ generates the first two principal-unit digits.

## 4. Consistency with the unequal tests

We check that the very same companions give the previously calculated unequal-level values. For $F=\sum d_j X^j=X^8+\sum_{i=1}^8 c_i X^{8-i}$ put
$$
 e_j=\overline{t^{-\lceil3j/4\rceil}d_j/d_0},\qquad
 h_j=\overline{t^{\lfloor3j/4\rfloor}c_j}.
$$
Write $Q_1=\theta(1+x)$ and $Q_3=\theta(1+t^{-2}B^{-3})$. Expansion of the displayed polynomials gives
$$
\begin{array}{c|c|c|c|c}
 r&(e_1,e_2,e_4,e_5)&(h_2,h_3,h_4)&Q_1&Q_3\\\hline
 1&(0,a,0,0)&(0,0,0)&(-1)^a&(-1)^a\\
 3&(0,a+b,0,0)&(b,0,0)&(-1)^a&(-1)^a\\
 5&(1+b,c,0,b)&(0,b,0)&I^{-2}(-1)^{bc}&I^{-2}(-1)^{b(1+c)}
\end{array}.
$$
For the last column use $t^{-2}B^{-3}=x/(1+a x+d)$. At $r=1,3$ the quotient of this principal unit by $1+x$ starts at degree four. Through degree six the only terms that can occur are multiples of $x^2,x^3,xd$. Each has trivial strict trace by the Newton identities above. At $r=5$ the multiplicative digits for the two units in the order $(b,c)=00,01,10,11$ are respectively
$$
 \{2\},\{2,4,6\},\{2,3,4\},\{2,3,5,6\}
 \quad\text{and}\quad
 \{2,3,4\},\{2,3,5\},\{2,4\},\{2,6\}.
$$
This proves the two unit columns without transferring an earlier choice of model.



## 5. Lower levels from the integral

Let $y_0=w/M<3/4$ be the test level. We use $y_0$ to distinguish the rational level from the quartic element $y$ of §1. The common approximation at separation $3/4$ is scalar zero. On the two powers frames all weights are $-3i/4$. The first initial relation has nonzero constant term and the second is nilpotent. All possible shifts are multiples of $1/4$, so no shift equals $3/8$. The entire weak rectangle in (A) is strict. Both graph increments $vL'$ and $L'v$ are strict, and the Levi actions are their strict traces with opposite signs. This cancels the graph phase pointwise. For the octic field the forward action of $B^{-M}$ has phase $W^M$ by §1. The test trace is integral, so $\psi(8a_D)=1$. Scalars on both sides are trivial by centering. It follows that
$$
 \frac{P_Y}{W^M}
 =\theta(P_D(B)B^{-M})^{-1}\,\theta_D(F(D)/d_0).
 \tag{C}
$$
Both arguments are principal units by the level gap. On the right $\theta_D$ means the value after reduction to the underlying field coefficient as in §0. For tame tests this is the null coefficient and (C) gives one. The pair Swan is $6M$.

Write $P_D(X)=X^M+\sum_{i=1}^M q_i X^{M-i}$. We have
$$
 v(q_i)\ge-\lfloor i y_0\rfloor,\qquad
 v(d_j/d_0)\ge\lceil3j/4\rceil.
$$
These follow from the valuations of the roots of the two characteristic polynomials with multiplicity. For $M=3,4$ and $w=1$ the first argument has no possibly visible term except $q_1B^{-1}$, whose strict trace has residue $\overline{8q_1}=0$. The second argument has all shifts strictly greater than $y_0$. Thus the quotient is one.

For $y_0=1/2$ and $M=2,4$ the first argument adds only $q_2 B^{-2}$ at shift $1/2$ or higher, with all terms beyond $i=2$ invisible. The trace sign is $(-1)^{\alpha e_1}$ with
$$
 \alpha=\overline{t q_2},\qquad e_1=\overline{t^{-1}\operatorname{tr}B^{-1}}.
$$
This uses the strict group at $3/8$. The second argument adds only $(d_1/d_0)D$ at shift $1/2$ or higher, with the other terms invisible. Its strict trace vanishes by $\overline{t\operatorname{tr}D^2}=\overline{t(q_1^2-2q_2)}=0$. Thus
$$
                 P_Y/W^M=(-1)^{\alpha e_1}.
 \tag{D}
$$
In particular the polynomials $X^2-t^{-1}$, $(X^2-t^{-1})^2$, $X^4+t^{-1}X^2+t^{-2}$ and $(X^2-t^{-1})^2-t^{-1}X$ used for the quadratic, repeated quartic, three nonbinary-leading quartics and remaining quartic give $\alpha=1,0,1,0$, respectively. Formula (D) itself applies without any choice of these names.

At $M=3,w=2$ take $\pi_0^3=t$ and $D=-\pi_0^{-2}$ of polynomial $X^3+t^{-2}$. Use the two ordinary field characters with $v_*=\pm\mathrm i$ at $1+\pi_0$. The strict character gives $-1$ at $1+\pi_0^2$, so both values occur.  The first argument in (C) has value $Q_3$. For the second, the possible orders in $\pi_0$ are $3\lceil3j/4\rceil-2j$, namely $1,2,3,1,2,3,4,2$ for $1\le j\le8$. Thus it is congruent to
$$
 1+(e_1+e_4)\pi_0+(e_2+e_5+1)\pi_0^2 \pmod{\pi_0^3}.
$$
The dual character is inverse on these units. We get
$$
          P_Y/W^3=Q_3^{-1}v_*^{-(e_1+e_4\bmod 2)}
                                (-1)^{e_2+e_5+1}.
 \tag{E}
$$
The only use here of the character on the cubic at the first digit is on a field principal unit. Such a unit lies in $H^1$ and acts by the simple character on the full inducing space even in the presence of a nontrivial Heisenberg quotient. The two signs give distinct inertial families by the line test in §7. They exhaust the two rank-three Swan-two families by the numerical count, since any self-twist has order dividing both three and two.

## 6. Higher levels from the integral

If $y_0=w/M>3/4$ and $M\le4$ then $y_0\ge1$. We compare (A) for $B$ with (A) for $N$, the nilpotent companion of $X^8$ for the normalized product of eight trivial lines, keeping $D$ unchanged. Both pairs are disjoint. The reference value is $W(Y)^8$ by multiplicativity, including for nontrivial test center. The pair Swan is $8w$. Both first graded relations at the scalar meeting $y_0$ are $X^8$, coprime to the graded relation of $D$. Write $P_D(X)=\sum f_i X^i$. Then
$$
 v(f_i/f_0)\ge\lceil i y_0\rceil,\quad v(f_0)=-w,\quad
 v(c_j)\ge-\lfloor 3j/4\rfloor .
$$
In the common numbered frame of weights $-iy_0$ the difference $B-N$ is confined to the last column and has shift at least
$$
 \min_j ((j-1)y_0-\lfloor 3j/4\rfloor)\ge0.
$$

Here it is important to compare the weak evaluations, even if the rectangle is larger than the strict one. Normalize the two initial rows to have value one on their input vectors. On the terminal weak group use upper unipotent times lower triangular elimination. The upper characters agree since the two flags are monic. A lower entry $p$ places below the diagonal has valuation at least $(p+1/2)y_0$ for the increment. It stays weak on decreasing the scalar cut to $3/4$ and is strictly above the half cut there. Elimination preserves these bounds since the weak increment lattice is positive and multiplicative. In (B) we can therefore return the lower factor to that common cut and use the strict characters there. Their difference is invisible because $B-N$ has nonnegative shift at $y_0$ and the increment positive shift. Thus the two first Whittaker rows agree on the entire terminal weak group. The map $L'$ is unchanged, since the powers are reduced modulo the same test polynomial. The extra graph phase pairs $B-N$ with $vL'$ of positive shift, hence is one. Both frame signs are shared, even when the test trace is nonintegral.

The forward difference, after removing the central $f_0$, is the inverse action of
$$
        T_0=P_D(B)/f_0=1+\sum_{i\ge1}(f_i/f_0)B^i.
$$
This is a principal unit in the initial octic field. At separation both normalized translations are units in the truncated graded algebra, with nonzero constant term. On the reference the translated action at the initial cut is one by reduction modulo $X$. The projected actions therefore have the indicated ratio by (B). The changed reverse translation is $C=F(D)D^{-8}$. Its increment has shift at least
$$
 \min_j(jy_0-\lfloor 3j/4\rfloor)\ge y_0.
$$
Thus it acts by the strict character on the projected test vector, also after any weak action by R Lemma 7.1(ii). Higher inverse terms are invisible. Its inverse in the denominator leaves the direct sign
$$
                   \psi\left(\sum_{j=1}^8 c_j\operatorname{tr}D^{1-j}\right).
$$
For $y_0>1$ this is one since $c_1=0$, and all terms of $T_0-1$ have shift at least $i+1-3i/4>3/4$. Therefore $P_Y/W(Y)^8=1$ in this case.

For $y_0=1$ let $z_i$ be the eigenvalues of $D^{-1}/t$ on grades, counted with multiplicity in the algebraic residue field. Write $R=\sum_i z_i$, $E_j$ for their elementary symmetric sums and $P_3=\sum_i z_i^3$. These are binary. The reverse sign is $(-1)^{(h_2+h_3)R+h_4P_3}$ because only $j=2,3,4$ can contribute and $\sum_i z_i^2=R$. In the forward translation use $x=tB$ and remove $(1+x)^R$. The remaining increment through shift $3/4$ is
$$
                   E_2 x^2+(E_3+R E_2)x^3 .
$$
Indeed the inverse polynomial reduces to the product of $1-z_i x$ on the indicated coefficients. Extra coefficient digits have shift at least one more. This remainder is strict. Newton's identities give $\overline{t^2\operatorname{tr}B^3}=h_3$ and $\overline{t^3\operatorname{tr}B^4}=0$. The square of $1+x$ has only the $x^2$ increment to the precision in use. Hence
$$
 \boxed{\quad Q_1^2=(-1)^{h_3},\qquad
 P_Y/W(Y)^8=Q_1^{-R}(-1)^{(h_2+h_3)R+h_3 E_2+h_4P_3}.\quad}
 \tag{F}
$$
Here $R$ in the exponent of $Q_1$ is zero or one. In the 28 families $h_4=0$ by §4. The input on a single binary digit is $Q_1^{-1}(-1)^{h_2+h_3}$, and its square detects $h_3$. Thus this one line value determines the result at every higher level, once the leading digits of the test have been fixed.


## 7. Identifying the lower inputs by line tests

Here is a choice-independent check of the labels used in the Fourier comparison. Let $\chi$ be the binary break-one line trivial on $t$, so $\chi(1+tz)=(-1)^{\bar z}$ for integral $z$. For a centered lower test put
$$
                 H_Y=\frac{W(Y\chi)}{W(\chi)^M}.
$$
On the dual test use its actual field coefficient $D_*$ on all copies, without a cyclic nilpotent addition. Its characteristic polynomial is $P_D$. In the cases $y_0=1/2,2/3,3/4$ above we obtain
$$
 H_Y^{-1}=\frac{W(Y^\vee\chi)}{W(\chi)^M}
   =\theta_D(1+tD_*)^{-1}
               (-1)^{\sum_{i=2}^M\overline{t^{i-1}q_i}} .
 \tag{G}
$$
The first equality is by duality since the central sign cancels, $\chi^2=1$ and the test is centered. For the second use the Godement–Jacquet equation on the chain of period $e$ of the parameter. Take the inverse strict trace character of $D_*+t^{-1}$ as test function on $1+\mathfrak P^{\lfloor e/2\rfloor+1}$, where $\mathfrak P$ is the chain radical. On this group all determinant terms of order at least two are invisible to $\chi$, and the level of $D_*$ is less than one. The direct coefficient is one there after cancellation. Trace duality gives translated support
$$
 (D_*+t^{-1})(1+\mathfrak P^{\lceil e/2\rceil}).
$$
The inverse coefficient removes the $D_*$ trace on the whole remaining increment group. The fixed translation acts by $\theta_D(1+tD_*)^{-1}$ apart from its scalar and the determinant twist. The scalar acts trivially by centering. The factor $\psi(M/t)$ is the corresponding $M$-th power of the line phase, so cancels in the quotient. In particular one should not replace $\psi(1/t)$ itself by a residue sign in mixed characteristic. The remaining $\psi(\operatorname{tr}D_*)$ cancels the $q_1$ digit in $\chi(\det(1+tD_*))^{-1}$, giving the stated exponent.

For odd $e$ the translated group is strict for the scalar part too. For even $e$ the degree $e/2$ entries connect opposite grades. Choose lifts supported in these slots. Their trace is zero and the quadratic determinant digit is the sum of products of opposite entries, paired by transpose. Each pair contributes $1+1+1-1=2$ to the sum. This also works for repeated grades by using each matrix entry separately. Terms of degree at least three in the determinant have valuation greater than one. Thus the remaining sum is positive, proving (G).

For $y_0=1/2$ the field unit has strict value one by the trace calculation in §5, and (G) gives $H_Y=(-1)^\alpha$. In the cubic it gives $H_Y^{-1}=-v_*=v_*^{-1}$. For the monic quartic $Z_{a'}$ it gives $H_Y^{-1}=m^{-1}(-1)^{1+a'}$. These four quartic values are distinct. In the coordinate of the perturbed quartic the $q_2$ term changes by one and the first-unit value used in the test changes by a sign relative to the label in the original monic coordinate. This preserves (G). The extension at a quartic prime $y$ may be chosen with $\lambda_D(y)=W(Y)$, since the odd-index standard trace calculation has trace zero and the center is one. The equation $y^4=t(1+a'y)$ forces $W(Y)^4=m^{a'}$ in the original coordinate, allowing the lifts $1,1,\exp(-2\pi\mathrm i/16),\exp(2\pi\mathrm i/16)$ in the indicated order. The numerical rank-four count gives four families at Swan three, all torsion one by coprimality. Thus the four line values and their standard roots suffice without assuming any rank-eight labeling.

## 8. Coverage and verification

The formulas cover $4+8+16=28$ proposed octic families. The standard root and the quartic phases given by §3 have simultaneous square choices in the centered lifts. In each family $W^4=I$ has four roots. For any fixed one, the nearest phase in §3 has two square roots. Indeed a centered unramified twist of prime value $\zeta$ with $\zeta^8=1$ multiplies $W$ by $\zeta^6$ and the nearest phase by $\zeta^{18+r}$. The kernel of $\zeta\mapsto\zeta^6$ on these twists has order two and $18+r$ is odd. This also excludes a nontrivial self-twist and proves the eight actual lifts. Other unramified parts in either slot are restored by the same Swan exponents. The ordinary pair conductor is $8M$ plus the pair Swan.

Run `python -B workclose/check_six_split.py` from the project directory. [This check](check_six_split.py) uses integer Laurent polynomials for all ten monic octics, verifies the digit expansions modulo the seventh power of the octic prime, and checks the mask radical and both fourth-cut sums. The function `split_one` in [the exact checker](../workdirect/scalar_six.py) uses §§3–4 with (D), (E) and (F). Its equality with the 224 arithmetic rows is checked before reading any archived table. These 224 tuples are distinct. This proves distinctness of the split constructions as well, since equal representations would have identical tuples. The analytic argument for the split values uses (A)–(B) and simple-character and conductor theory from R, the standard functional equation, and the indicated lower-rank numerical counts. The argument is independent of a rank-eight correspondence. It uses the split parts of the cited preprint as mathematical inputs, without certifying all of its separate statements. The finite check concerns phases and conductor lists, and does not certify the analytic integral identities. The 70 torsion-two families and the other Swan layers are outside this calculation.


