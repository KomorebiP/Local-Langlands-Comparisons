# Seven tests for rank eight at Swan six

We work over a local field with residue field of order two. We use the normalizations and local inputs of [Reciprocal cuts](../paper/ReciprocalCuts.tex), including the lower comparisons through rank four, the Fourier recursion, the split formula, and compatible boundary polynomials for the prescribed tests. The latter compatibility at level one includes the regular probe identifications used in the scalar argument. For one quotient below we specify the coprime equal-level integral separately. We use no rank-eight correspondence.

## The reduction

Let $X$ on either side have rank eight and Swan six. Center the determinant or central character at the prime $t$. We write $W$ for the standard root at $1/2$ and $P_Y$ for the ordinary pair root. The additive character has conductor ideal $\mathfrak p_F$. Write $R$ for the normalized quotient in the paper, always putting the shallower row first. Write
$$
 P=1+T,\qquad J=1+T^3,\qquad U=H_{X,1}(P),\qquad
 (-1)^B=U^2,\quad (-1)^C=H_{X,1}(J).
$$
Thus $U$ is measured by the break-one line. Let $D$ be the quadratic of Swan one and let $L_+,L_-$ be the two cubics of Swan two, all up to unramified twist. Put
$$
 (-1)^\alpha=R(D,X),\qquad q_\pm=R(L_\pm,X).
$$
There are four quartics of Swan three. Denote the two with $H_{Y,1}(P)^2=1$ by $Y_0,Y_1$, in either order. The other two have square $-1$. These distinctions are intrinsic by the lower line comparisons. All named tests may be centered.

**Proposition.** On both sides, for every one of the four quartics $Y$,
$$
 C=\mathbf 1_{\operatorname{Sw}(X\times Y)=24},\qquad
 q_+/q_-=(-1)^{\alpha+C},\qquad
 q_\pm^2=(-1)^{B+C+\alpha(1+C)}.                    \tag{1}
$$
When $C=1$ we also have
$$
 P_{Y_1}/P_{Y_0}=(-1)^{B+\alpha}.                    \tag{2}
$$

In particular, for a proposed pair of centered rows the following seven comparisons suffice for all ordinary factors through rank four at unrestricted conductor.

* We compare the standard factor and the break-one line.
* We compare one fixed cubic of Swan two.
* We compare all four quartics of Swan three, including conductors.

Indeed the quartic conductors give $C$. When $C=0$, the cubic square and $U^2$ give $\alpha$. When $C=1$, use (2) instead. The second cubic follows in both cases. If we omit the coprime integral input to (2), we may retain $D$ as an eighth test.

For completeness, $P,J$ generate $G_3$ since $P$ has order four and $J$ is outside its cyclic subgroup. The [forward endpoint](../paper/boundary.tex) has truncation $6/(8-6)=3$. Hence $U,C$ determine every test of level one. At level $1/2$ the [reverse endpoint](../paper/binary.tex) has $h=2,v=6,c=4$ and truncation one. The polynomial of $D$ is $1+T$, so $\alpha$ determines all such tests. The levels strictly below $1/2$ or above one follow from the reciprocal cuts. The only intervening levels through rank four are $2/3$ and $3/4$. These arguments use unramified shallow determinants, as follows from the level bound and the binary residue field. The pair Euler factors are one, unequal-level Swans are the product of the ranks times the larger level, and the conductor law restores unramified translates. Thus the conclusion applies to the full factors. We do not claim minimality.

## Arithmetic proof

For inputs of slope below one we transfer to $\mathbf F_2((t))$ at length one. For the evaluation of $H_{X,1}$ itself in mixed characteristic we use the [mixed-characteristic endpoint](../paper/boundary.tex), which transfers the shallow row and the prescribed digit. Work in the Fourier coordinate $u$. The wild transform $V$ of $X$ has rank two and slope three. The transforms of $D$, the cubics and the quartics are lines $\chi$ of respective breaks one, two and three. The local Fourier equivalence is bijective on these classes up to unramified twist. In particular, the two break-two lines take opposite values $\pm i$ on $1+u$. We normalize each line to be trivial on $u$.

We explain precisely which factors pass through the [Fourier recursion](../paper/fourier.tex). Put the small row first and subtract its tame comparison. If the original pair has full pair Swan $6\dim Y$, the virtual Swan is zero. The recursion gives the same virtual Swan after transformation. In the case of a quartic, a drop on the original side is equivalent to
$\operatorname{Sw}(V\chi)<6$, since the new tame term has rank $-1$. Thus **in the absence of a drop** the transformed positive term is pure of slope three. In this case the normalized root is
$$
 \frac{P_Y}{W(X)^{\dim Y}}=
 \frac{W(V\chi)}{W(V)}.                              \tag{3}
$$
Indeed the initial virtual tame correction can be replaced by minus $\dim Y$ trivial lines by the determinant-one tame twist law, using centering. At the output the tame term plus one is tame of rank zero and trivial determinant, since the comparison determinant is trivial on $u$, $\chi(u)=1$ and the residue field is binary. It therefore disappears against $V$ by the same law. Both virtual pairs have rank and Swan zero, no inertia invariants in their summands and determinant one on the relevant prime. This kills the Tate, differential and conductor corrections for $dx$, $x=1/t$, and $du$. Here $q^{-\operatorname{Sw} Z}=1$ in the recursion. On the right we take the constant-coefficient additive sign. In particular the use of (3) at equal levels is confined to full Swan. For noncentered small rows we first center, as the ratios with the prescribed determinant corrections are unchanged.

On principal units $H_{X,1}=(\det V)^{-1}$. At the last group of $V$ the digits are either twice the binary digit or a conjugate nonbinary pair. To see this, the last group acts by scalars on each irreducible wild constituent. In dimension two its tame inertia orbit has odd size dividing two. For a scalar invariant over the unramified degree-$f$ field, the Frobenius fixed-space argument of the mixed-characteristic endpoint at the last lower index bounds the number of invariant characters by $2^f$. The $2^f$ line digits of break at most three exhaust them, by restriction to that group. Thus the determinant value on $1+u^3$ is $+1$ in the repeated case and $-1$ in the conjugate case, by transfer and residue trace. Twisting by any binary line of break three lowers the Swan exactly in the first case. This proves the conductor assertion. The four choices of the transformed line have arbitrary fourth roots on $1+u$ and value $-1$ on $1+u^3$, giving the stated two pairs of quartics by the forward endpoint.

To compute the other two identities in (1), use only the **quadratic** partner of $V$ and the [unequal-level matrix formula](../paper/split.tex) for character twists. Let $\delta$ denote its dual parameter, with characteristic polynomial including multiplicities. Write
$$
 d_0=\det\delta=u^{-6}(1+a u+O(u^2)),\qquad
 \operatorname{tr}\delta=u^{-3}(C+B u+O(u^2)).
$$
The trace expansion follows from the strict character on $1+u^3,1+u^2$ and determinant compatibility. In characteristic two
$$
 \operatorname{tr}\delta^{-1}=u^3(C+f u+O(u^2)),\qquad f=B+aC.
$$
For $\chi$ of break $j=1,2$ use the scalar parameter $u^{-j}$, which has the required strict restriction. In the matrix formula the frame is trivial and the three factors are
$$
 \chi(d_0^{-1}),\quad
 \chi(1+u^{-j}\operatorname{tr}\delta^{-1}+u^{-2j}d_0^{-1})^{-1},\quad
 \theta_\delta(1+u^{-j}\delta^{-1})^\ell .
$$
Here $\ell$ denotes multiplicity. For $j=1$ the second factor is one and the third is the strict trace of a scalar in dimension two, hence one. So $a=\alpha$. For $j=2$ changing the cubic changes the first two factors by $(-1)^a,(-1)^C$ and leaves the third unchanged. Squaring the first two gives these same two signs. The square of the third is the strict trace at $u^{-4}\delta^{-2}$, namely $(-1)^f$. This gives (1).

For (2) the nonbinary digits give $V=\operatorname{Ind}_{E}\rho$ over the unramified quadratic field in the output coordinate. Write $c\in\mathbf F_4\setminus\mathbf F_2$ and $m\in\mathbf F_4$ for the coefficients of $\rho$ on $1+zu^3,1+zu^2$ under the absolute trace pairing. We have $B=\operatorname{Tr}(m)$. Twisting $\rho$ by the norm lift of the binary break-one line changes its root by $(-1)^{\operatorname{Tr}(m/c)}$. Indeed in the line sum using the argument $u^{-3}$, averaging over $1+zu^2+wu^3$ forces the first two unit digits to be $c,m$. The norm lift evaluates on that unit by the displayed sign. The induction constants cancel. Hence $\alpha=\operatorname{Tr}(m/c)$ by (3). The transformed lines of $Y_0,Y_1$ differ by the binary break-one line. Both have degree-two coefficient zero because their first-unit squares are one. Their norm lifts change $c$ to $c+1$ and leave $m$ unchanged. Applying the same sum to their quotient gives exponent $\operatorname{Tr}(m/(c+1))=B+\alpha$, as $1/(c+1)=1+1/c$. This proves (2).

## Split proof

Use a parameter $A$ for the large row, with polynomial $Z^8+\sum a_j Z^{8-j}$. Put
$$
 e_j=\overline{t^{-\lceil 3j/4\rceil}a_{8-j}/a_8},\qquad a_0=1.
$$
The leading unit of $t^6 a_8$ is one. The [reverse formula](../paper/binary.tex) at $h=2$ gives $\alpha=e_1$ by strict trace and the vanishing logarithmic term. The dual parameter may be taken with opposite sign and all these residues are unchanged. The forward formula gives
$$
 B=\overline{t^2a_3}=e_5,\qquad C=\overline{t^3a_4}=e_4 .
$$
Indeed at $P^2$ the logarithmic term vanishes and the strict trace is $t^2\operatorname{tr}(A^3)$, reducing to $t^2a_3$ by Newton's identities. At $J$ the strict trace $t^3\operatorname{tr}(A^4)$ reduces to zero by the same identities and the bounds $v(a_j)\ge-\lfloor3j/4\rfloor$. The only logarithmic term is the one at degree three. These are residue computations in either characteristic.

After trivializing the uniformizer symbol the initial relation is $Z^8+C Z^4+1$. The quartic relation is $Z^4+1$. For $C=1$ these are coprime. For $C=0$ the return map of $t^3 A^4$ is the identity since it is multiplication by the residue of a field unit, including on repeated copies. On a common chain the invertible degree $-3/4$ symbol is determined up to graded conjugacy by its return maps on the grade cycles, by transporting bases around each cycle. For period eight we stagger the two quartic copies. Thus the scalar predecessor gives agreement at the top cut exactly for $C=0$. The distance and conductor criterion used in [S6-top-matrix §1](../companion/supplement/S6-top-matrix.md) gives exactly the asserted drop.

For the two cubics use $w^3=t$ and parameter $w^{-2}$. Their characters have opposite values on $1+w$ and square $-1$ there. In the matrix formula the small field argument modulo $w^3$ is
$$
 1+(e_1+e_4)w+(e_2+e_5+1)w^2.
$$
This follows by retaining the powers $3\lceil3j/4\rceil-2j\le2$. The other unit is $1\pm t^{-2}A^{-3}$ up to dualization. Consequently the ratio is $(-1)^{e_1+e_4}$. Squaring the other unit leaves a strict increment with trace $t^{-4}\operatorname{tr}(A^{-5})$ up to sign. The cross term containing $2$ has valuation at least $1+1/4>3/4$. Newton's identity reduces this trace to $e_1e_4+e_5$, since only the fourth elementary sum times the first trace and the fifth elementary sum survive. Including the square of the small character proves (1).

Finally use the minimal quartic parameter $D'=w^{-3}$ with $w^4=t(1+w^3)$. The two principal characters differ by the sign on the first unit modulo the second, with common strict character. They are the two real-endpoint quartics since the strict trace $t^2\operatorname{tr}((D')^3)$ reduces to zero by the defining equation. They exhaust that pair by the coprime parametrization of the forward endpoint. Use the dual test in the integral.

For clarity the **only equal-level phase input** to this reduction is the coprime translation in [S6q-matrix §2, equation (3)](../companion/supplement/S6q-matrix.md). When $C=1$ both initial relations are coprime at the scalar meeting. All powers weights and rectangular shifts there lie in $\tfrac14\mathbf Z$, so the weak bound $3/8$ is strict. In taking the quotient the forward translations are identical, and the reverse translation is the same unit $t^6 P_A(D')$ evaluated by the two different characters. The frame and volume cancel. Only its first unit digit matters. Its constant is one by coprimality and the only indices with weight one in $w$ are $j=3,7$, since $3j-4\lfloor3j/4\rfloor=1$ there and $t=w^4/(1+w^3)$. The digit is therefore $\overline{t^2a_3}+\overline{t^5a_7}=B+\alpha$. This proves (2) without using the tabulated interior characters.

## A construction on all 48 families with no quartic drop

**Theorem.** Under the local inputs of the paper, including the joint flag evaluations at a coprime scalar meeting, the 48 Swan-six families with $C=1$ have a simultaneous injective assignment, preserving centers, unramified translations and every factor in the proposition. This accounts for 192 centered classes. We give a fresh assignment by Fourier lines. No proposed arithmetic table of rank-eight roots enters the construction.

### The fourth power from the two orders of the pair

Choose the unramified shift of $V$ with $\det V(u)=1$. Its remaining ambiguity is the unramified sign, which has no effect on roots of Swan six. For any quartic $Y$ of Swan three, write $\chi$ for its Fourier line with $\chi(u)=1$. When $C=1$, equation (3) and the same argument in the opposite order give
$$
 \frac{P_Y}{W(X)^4}=\frac{W(V\chi)}{W(V)},\qquad
 \frac{P_Y}{W(Y)^8}=\frac{W(V\chi)}{W(\chi)^2}.             \tag{4}
$$
Here is a check of the unramified normalization in the second equality. Write the actual transformed large term as $V\nu$, with $\nu$ unramified, and denote the virtual tame term of rank $-2$ by $T$. The determinant on $u$ of $V\nu+T$ is one. After tensoring by the actual transformed line, $\nu$ contributes $\nu(u)^6$ by full Swan and the tame term $T+2$ contributes $\det T(u)^3=\nu(u)^{-6}$. The latter equality of factors follows by the tame determinant twist law, as a tame determinant over the binary residue field is unramified. Shifting the transformed line has no effect in the virtual ratio. This proves the normalization, and also justifies the rank-one version in (3).

For a real-endpoint quartic the transformed line is quadratic so $W(\chi)^2=1$. Its centered split partner has $W(Y)^4=1$ by the strict calculation below. The lower comparison identifies the standard roots. Cancellation in (4) therefore gives
$$
             W(X)^4=W(V),\qquad P_Y=W(V\chi)
             \quad\text{for all four quartics}.               \tag{5}
$$
We used both orders of the pair at full Swan. We will need no determinant formula for an individual Fourier transform at a conductor drop.

### The parameters

Write $k=\mathbf F_4$, $\Psi(x)=(-1)^{\operatorname{Tr}_{k/\mathbf F_2}(x)}$ and fix one nonbinary $c$ in $k$. Thus $c^2=c+1=c^{-1}$. On the arithmetic side we have
$$
 V=\operatorname{Ind}_{k((u))}^{\mathbf F_2((u))}\rho,\qquad
 \rho(u)=-1,\quad \rho|_{k^\times}=\xi.
$$
The prime value follows from the sign of the unramified quadratic permutation. Select the conjugate of $\rho$ with last digit $c$. Put
$$
 \rho(1+xu^3)=\Psi(cx),\qquad \rho(1+xu^2)=\Psi(ax),\qquad
 \rho(1+xu)=\Lambda(x).
$$
Here $a\in k$ and $\rho$ is trivial on fourth units. There are four choices for $\Lambda$ and three for $\xi$. The local Fourier equivalence thus gives $4\cdot4\cdot3=48$ inertial families. In particular no enumeration of octic extensions is needed. The unramified stabilizer has order two by induction from the two distinct last digits and the compatibility of the transform with constant twists.

On the split side let $E/F$ be unramified quadratic and take
$$
 w^4=t(1+[a]w+w^3),\qquad A=[c]w^{-3}
$$
where brackets denote multiplicative lifts. The polynomial is separable and Eisenstein over $E$. The valuation of $A$ and the nonbinary residue of $t^3 A^4$ give degree eight over $F$ and minimality. We use the minimal type on the period-four chain. At stratum index three its first group is $U^1_{E(w)}U^2_{\mathfrak A}$ and the strict trace is prescribed on $U^2_{\mathfrak A}$. On the field units take residue character $\xi$, with first-unit function $\ell(x)=\theta(1+[x]w)$ specified by
$$
        \Lambda(x)=\ell(cx)\,\Psi(cx^3+a^2x).                    \tag{6}
$$
The second and third digit values on the field are $\Psi(cax)$ and one by the strict trace of $[c]w^{-3}$, since the trace of $w^{-1}$ reduces to $a$ and the degree is four. This character exists. Indeed multiplication of first units gives
$$
 \Lambda(x)\Lambda(y)/\Lambda(x+y)=
          \Psi(axy+cxy(x+y)).
$$
The coboundary of the cubic term in (6) cancels $cxy(x+y)$, leaving precisely the required rule $\ell(x)\ell(y)/\ell(x+y)=\Psi(caxy)$. All calculations through degree three in $w$ take place in characteristic two, also over mixed-characteristic $F$. Thus the field and strict characters agree on their intersection. Use the multiplicity-one minimal type construction, choosing the extension on a field prime to center at $t$. There are four choices, permuted transitively by the centered twists, since the norm of a field prime has valuation two. The unramified quadratic sign acts trivially on the inducing group.

### Arithmetic evaluation

Put $I=W(X)^4$. For the line $\chi$ write
$$
 \chi(1+u^3)=(-1)^d,\qquad \chi(1+u^2)=(-1)^b,\qquad
 \chi(1+u)=\eta .
$$
These bits also include the lower probes of breaks one and two and the trivial line. Then for $z=c+d$, $x=(a+b)/z$ we have
$$
 W(V\chi)=
 \xi(z)^{-1}\Lambda(x)^{-1}
 \eta^{-\operatorname{Tr}(x)}
 (-1)^{b[x\ne0]+d\operatorname{Tr}(x)}.                        \tag{7}
$$
Here and below the absolute trace in an exponent of a fourth root is lifted to zero or one. To verify (7), the norm of $1+xu$ is $1+\operatorname{Tr}(x)u+x^3u^2$. Separating its first and second units introduces the third digit $\operatorname{Tr}(x)x^3=\operatorname{Tr}(x)$. In the Tate sum of the twisted inducing line with argument $u^{-3}$, averaging on the second and third units forces the unit to be $z+(a+b)u$ modulo $u^2$. On this representative the additive phase is one, and the number of surviving terms cancels the normalization. The prime factor $\rho(u)^3=-1$ cancels the unramified quadratic induction constant $-1$ for the conductor ideal $(u)$.

Using (6) and $\operatorname{Tr}(c)=1$ now gives
$$
 I=\xi(c)^{-1}\ell(a)^{-1},\qquad
 U=\ell(c)^{-1}\Psi(a+c).
                                                               \tag{8}
$$
In the first formula the extra sign is trivial since $c(a/c)^3+a^2(a/c)=a^3(c+c^2)$ has zero trace. The second follows directly from the determinant on $1+u$.

We identify the probes by the lower comparison of their own break-one factors. For a cubic with parameter $v_0^{-2}$, $v_0^3=t$, write $v=\theta(1+v_0)=\pm i$. Its forward endpoint is $-v^{-1}$ by the logarithmic term at degree two. Thus $\eta=-v$. For a quartic with parameter $v_0^{-3}$, $v_0^4=t(1+bv_0+v_0^3)$, let $s=\theta(1+v_0)$ for the ordinary test. Then $s^2=(-1)^b$. Its forward endpoint is $s^{-1}(-1)^{b+1}$, whence $\eta=s(-1)^{b+1}$. Indeed the field unit has first two digits $1,b$ and the three logarithmic coefficients reduce to $b,b,1$, respectively. All four values are distinct. The endpoint on the arithmetic side is the inverse character of the Fourier line, giving exactly these labels.

Set $g=\operatorname{Tr}((a+1)/c)$ and $h=1+\operatorname{Tr}(a/c)+[a\ne0]+\operatorname{Tr}(a)$ modulo two. For the cubic, divide (7) at $(d,b,\eta)=(0,1,-v)$ by (8). For the quartic take $(d,b,\eta)=(1,b,s(-1)^{b+1})$. We obtain
$$
 \begin{aligned}
 q_v&=(-1)^h v^{-g}\ell(1)^{-1},\\
 P_Y&=\xi(c)\ell(c^2(a+b))^{-1}
          s^{-\operatorname{Tr}(c(a+b))}(-1)^{b[a\ne b]} .
 \end{aligned}                                                 \tag{9}
$$
For the first simplification use $\ell(a)/\ell(a+1)=\ell(1)^{-1}\Psi(ca^2)$. The remaining exponent is
$\operatorname{Tr}(ca^2+c(a+1)^3+a^2(a+1)/c)+g+[a\ne1]=h$.
In the second, $x=c(a+b)$ and $cx^3+(a^2+b)x=0$, cancelling the additional signs.

### The same evaluations on the minimal types

We give details because the comparison of a full-Swan pair at equal slopes requires more than the unequal-level formula. For the standard factor use the strict trace vector in the Godement–Jacquet functional equation as in [S6-standard §1](../companion/supplement/S6-standard.md). With inverse strict character on $1+\mathfrak P^2$ the Fourier support is
$A+\mathfrak P^{-1}=A(1+\mathfrak P^2)$
by trace duality. On this translate the linear phase cancels the inverse matrix coefficient on the strict vector. Thus the root is the action of $A^{-1}$ times the additive trace phase, with the positive normalization fixed by unitarity. The trace is integral and the fourth power kills its sign. By centering,
$$
 W(X)^4=\theta(t^{-3}A^{-4})=\xi(c)^{-1}\ell(a)^{-1}.
$$
Here $t^{-3}A^{-4}=[c]^{-4}(1+[a]w+w^3)^3$ and $\ell(a)^4=1$. The same calculation on the real-endpoint quartic has $c=1,a=0$, so its fourth power is one as used in (5).

For the following computations let $P_{a,c}$ be the polynomial of $A$ over $E$ with coefficients $p_j$ at $Z^{4-j}$. Newton's identities give
$$
 \overline{t p_2}=c^2a^2,\qquad
 \overline{t^2p_3}=a,\qquad
 \overline{t^3p_4}=c .
$$
For example $w^{-1}$ has polynomial $Z^4+[a]Z^3+Z-t^{-1}$. To take cubes of the roots one can use the identity
$\sum_{i<j}(r_i r_j)^3=e_2^3-3e_2(e_1 e_3-e_4)+3(e_1^2 e_4+e_3^2-2e_2e_4)$
with $e_i$ the elementary sums of the four roots. The other two coefficients follow by taking the first sum of the reciprocal cubes and the full product. Passing to the ground polynomial $P_A=P_{a,c}P_{a^2,c^2}$ gives the three logarithmic coefficients for the line as $\operatorname{Tr}(ca),\operatorname{Tr}(a),\operatorname{Tr}(c)$. The forward unit $1+tA$ has first two digits $c,ca$, giving action $\ell(c)\Psi(ca)$. This proves the second equality of (8).

For the cubic, the coefficients $e_j$ defined in the split proof are
$$
 e_1=\operatorname{Tr}(a/c),\quad
 e_2=\operatorname{Tr}(a/c)+[a\ne0],\quad e_4=1,\quad
 e_5=\operatorname{Tr}(a).
$$
Indeed the first two sums of $A^{-1}$ over $E$, divided by $t,t^2$, reduce to $a/c,a^2/c^2$. This follows either from the displayed coefficients or by reciprocation. In taking the product with the conjugate polynomial the first digits multiply to $[a\ne0]$. The other unit $1+t^{-2}A^{-3}$ has digits $1,0,a^2$ through degree three, hence action $\ell(1)$. Substitution in the unequal-level formula gives the cubic in (9), with the inverse action of the small character at digits $g,e_2+e_5+1$.

For the quartic use its dual with parameter $D'=v_0^{-3}$ and character value $s^{-1}$ on $1+v_0$. Negating a parameter changes the strict character by an invisible term since $v_F(2)\ge1$ in mixed characteristic. The two exact minimal parameters have coprime initial relations at the scalar meeting. In the joint flag formulas of [the split calculation](../paper/split.tex), the graph integral is entirely strict because all shifts belong to $\frac14\mathbf Z$ and the weak bound is $3/8$. The traces of the two diagonal increments cancel the graph phase, by cyclicity and the graph defect, and products of increments have shift greater than $3/4$. Thus the integral contributes a positive volume after translation. The terms from the monic frames have trivial sign because the integral traces occur with factors eight and four. The normalizing characters of the centers are trivial. The two translations commute with the projectors and are invertible on the initial grades after removing their prime powers. This is the coprime part of the joint flag argument, using the identities of Ueda R §§7, 18 as in [S6q-matrix §2](../companion/supplement/S6q-matrix.md). In particular the forward evaluation is nonzero. Taking the phase leaves the inverse character at $t^3P_{b,1}(A)$ and the direct dual character at $t^6P_A(D')$. We have used the actual minimal representatives throughout.

The two unit computations through the second digit are
$$
 \begin{aligned}
 t^3P_{b,1}(A)&\equiv c^2(1+c^2(a+b)w+b(1+c^2a)w^2),\\
 t^3P_{a,c}(D')&\equiv c^2(1+c(a+b)v_0+(a^2+cab)v_0^2).
 \end{aligned}
$$
We write the coefficients as residues because the third unit digit acts trivially. In the first line the strict correction is $(-1)^{b\operatorname{Tr}(ca+a)}$. In the second take the product with the conjugate. Its first digit is $\operatorname{Tr}(c(a+b))$ and its second is $\operatorname{Tr}(a+cab)+[a\ne b]$. The two signs multiply to $(-1)^{b[a\ne b]}$. The residue character on the first unit contributes $\xi(c^2)^{-1}=\xi(c)$. This proves the quartic formula in (9) and completes the comparison.

The four centered lifts of a fixed family have distinct standard roots because the stabilizer has order two and the shift exponent is six. Choose the unique matching root, then extend by unramified twists. Since the construction in (6) is invertible and the two nonbinary choices of $c$ are conjugate, this assignment has no duplicate arithmetic labels. The 48 joint records are distinct by the finite verification below, proving injectivity also on the split side. The conductor at any of the four quartics separates these rows from the remaining 50 families.

The independent computation [induced.py](six/induced.py) evaluates (6)–(9) over $\mathbf F_4$ in exponents modulo 24. It checks the two multiplication laws, all 192 full-Swan quartic phases, the line, the quadratic and both cubics. It also compares the resulting multiset with the archived arithmetic and split records. In particular the assignment agrees at the level of factor records without requiring any identification of a Fourier line with a particular tower in the older parametrization.

~~~text
python -B closure/six/induced.py
~~~

## Fourier normalization at every quartic contact

We now lower the arithmetic dimension for the remaining 50 families. In this part $Y$ is any of the four centered quartics and $\chi$ is its normalized Fourier line. We keep the normalization $\det V(u)=1$ and write
$$
       k_Y=\operatorname{Sw}(V\chi),\qquad d_Y=6-k_Y .
$$
Then
$$
 \boxed{\quad
 \operatorname{Sw}(X\otimes Y)=18+k_Y,\quad
 W(X)^4=W(V),\quad
 P_Y=W(V\chi)(-\zeta\,W(Y))^{d_Y},\qquad
 \zeta^2=W(X).
 \quad}                                                       \tag{10}
$$
Here one common square root and one common centered lift of $V$ are used for all four tests. Changing the square root and twisting $V$ by the unramified sign has no effect. In particular all four arithmetic comparisons reduce to character twists of a quadratic row. We prove the normalization since an unramified factor discarded before the drop would change (10).

### The prime in the Fourier coordinate

For a centered row $M$ of rank $n$ and Swan $v$ strictly between zero and $n$, let $M'$ denote its actual wild Fourier transform. Use the canonical extension, tame comparison $T$, and geometric factors $e_\omega$ of [the Fourier recursion](../paper/fourier.tex). We claim
$$
              \operatorname{ph}\det M'(u)=(-1)^{n+v}W(M)^{-1}.       \tag{11}
$$
The phase removes positive Tate scalars. The sign convention is that of [Guignard, Theorems 1.8 and 1.9](https://arxiv.org/pdf/1902.06523#page=7). In particular when inertia invariants vanish, the geometric factor for extension by zero has phase $(-1)^{\mathrm{rank}+\mathrm{Swan}}$ times the classical root for the specified differential.

The shifted Fourier transform of $T$ is lisse on the punctured line and tame at both ends by stationary phase. Its determinant is constant since the ground field has two residue elements. Denote its tame local transform by $T'=\mathcal F^{\infty,0}T_\infty$. The local exact sequence gives
$$
 \det T'(u)=
 \frac{D(T\otimes\mathcal L_{\psi}(x))}{D(T)} ,
$$
since the generic determinant evaluated at $u=1$ is the determinant of the shifted compact cohomology with kernel $\mathcal L_\psi(x)$ and the stalk at zero uses the trivial kernel. By the product formula this ratio equals
$e_{dx}(T_\infty\otimes\mathcal L_\psi(x))/e_{dx}(T_\infty)$.
All other local factors cancel, including that at zero since the kernel is lisse with trivial value there. The numerator has phase one. Indeed it has no inertia invariants, rank $n$ and Swan $n$. Its classical phase by tame replacement is the $n$th power of that of the binary Artin–Schreier line of digit one. The latter has prime value one by reciprocity, and its Tate sum for the constant-coefficient sign has phase one. The change to $dx$ costs no phase by centering. Here $\det T_\infty=\det M$ by the determinant argument of the recursion.

Apply now the same exact sequence to the comparison transform of $M-T$. Its determinant at $u$ equals one. The determinant of its stalk at zero is $D(M-T)=e_{dx}(M)/e_{dx}(T_\infty)$ by the product formula in virtual dimension zero. Consequently
$$
 \det M'(u)=\det T'(u)\, e_{dx}(T_\infty)/e_{dx}(M).
$$
The numerator on the right has phase one by the calculation just made. Taking the phase of the denominator gives (11). This argument does not identify a geometric factor on a tame summand with its ordinary epsilon factor.

### Applying the two orders at a drop

Write the actual transforms as $V\nu$ and $\chi\mu$ with $\nu,\mu$ unramified. Thus $\operatorname{ph}\nu(u)=\zeta^{-1}$ for a choice of $\zeta^2=W(X)$, and $\operatorname{ph}\mu(u)=-W(Y)^{-1}$. In either order of the Fourier recursion the virtual Swan is $k_Y-6$. On the original side it is $\operatorname{Sw}(X\otimes Y)-24$, proving the first equality in (10). Both virtual ranks are zero. The two geometric signs cancel because the two virtual Swans agree. Neither positive term has inertia invariants, since the original ranks differ and $V\chi$ is irreducible of rank two, even at Swan zero. The tame corrections are tensored with positive-level terms. The determinants of the virtual tensors are trivial on the primes by construction, so the differential changes cost no phase.

In the order with $Y$ first the transformed positive term contributes $W(V\chi)$ times the phase of $(\mu\nu)(u)^{k_Y}$. Its tame correction has rank $-1$ and determinant at $u$ equal to $\mu(u)^{-1}$. It contributes $W(V)^{-1}$ times the phase of $(\mu\nu)(u)^{-6}$ by the tame determinant law. With $X$ first, the tame term has rank $-2$ and determinant at $u$ equal to $\nu(u)^{-2}$. It contributes $W(\chi)^{-2}$ times the same phase of $(\mu\nu)(u)^{-6}$. Hence both right sides of (4) acquire exactly the same multiplier $(-\zeta W(Y))^{d_Y}$. Dividing the identities for a real-endpoint quartic still gives $W(X)^4=W(V)$, and substitution proves (10).

### The 22 remaining induced families

For torsion two the transformed induction from the quadratic field remains available, now with last digit $c=1$. Indeed the nontrivial unramified self-twist is preserved by the Fourier equivalence. Clifford theory gives the inducing line over the unramified quadratic. Use its unit parameters $a,\Lambda,\xi$ as before, without imposing (6). There are $4\cdot4\cdot3=48$ raw possibilities, of which four are Frobenius fixed. The others give 22 orbits. To see the fixed count, the residue character must be trivial, $a$ must be binary, and among the four extensions at each such $a$ exactly two are invariant. This also follows directly by testing $x\mapsto x^2$ on the unit multiplication law.

We give the entire arithmetic calculation without the auxiliary extension towers. Equation (7) at $d=0$ still gives the standard, quadratic and cubic data, and $U=\Lambda(1)^{-1}$. For a quartic put $m=a+b$ and
$$
 L(x)=\Lambda(x)\eta^{\operatorname{Tr}(x)}
             (-1)^{b[x\ne0]+\operatorname{Tr}(x)}.
$$
This is the first-unit function of the twisted inducing line. Its third digit vanishes and its second digit has coefficient $m$. The rank-two root in (10) is given by
$$
\begin{array}{c|c|c}
\text{condition}& k_Y & W(V\chi)\\ \hline
m\ne0&4&-\xi(m)^{-1}\,\tfrac12\sum_{x\in\mathbf F_4}L(x)^{-1}\\
m=0,\ L(x)=\Psi(rx),\ r\ne0&2&\xi(r)^{-1}\\
m=0,\ L=1&0&-1
\end{array}
$$
For the first row the second-unit average forces residue $m$ in the sum with argument $u^{-2}$. The prime factor is one and the induction sign is negative. In the next row the first-unit average forces residue $r$ and the two signs cancel. In the last row $\xi$ is nontrivial by irreducibility, and the normalized residue sum is one since $\Psi(1)=1$ and both nonbinary signs equal $-1$. The induction sign remains. As $d_Y$ is even, the archived normalized quartic value is simply $W(V\chi)W(Y)^{d_Y}$.

For the test lifts used in the archive one has $W(Y)=1$ in the real-endpoint group and $W(Y)=\exp(\mp2\pi i/16)$ for the two other tests in the order of their first-unit values $\pm i$. These choices exist by the strict quartic calculation, which gives $W(Y)^4=s^{-1}$, and by the centered shift exponent three. The independently generated [finite calculation](six/drop.py) checks all 22 simultaneous records, including all 88 normalized quartic values, against the archive. The resulting matching is by records, so we do not need to identify any chosen old tower with a specified Fourier line. To use these 22 records for the rank-eight conclusion still requires their **split** realization, including the Heisenberg action and the contact integrals. Formula (10) also applies to the other 28 families. The [quadratic calculation](Quadratic.md) evaluates the lower twists for these families.

~~~text
python -B closure/six/drop.py
~~~

## Assembly with the contact calculations

The construction supplies 48 of the 98 families under the stated inputs. The remaining 50 comprise 22 induced families with 88 centered lifts and 28 families of torsion one with 224 centered lifts. For these 50 we have reduced the comparison to seven tests. In the notation of [START-TORSION](../companion/supplement/START-TORSION.md) and [START-EQUAL](../companion/supplement/START-EQUAL.md), the residual local assertion is simultaneous realization on these 50 families of the standard fourth power, the break-one line quotient, one cubic quotient and the four quartic conductors and normalized roots. For the 22 induced families the arithmetic records have been independently recovered above. The [quadratic calculation](Quadratic.md) recovers all 28 remaining arithmetic records. We use the split evaluations for [22 induced](Contact22.md), [12 torsion-one](Contact12.md) and [16 further torsion-one](Contact16.md) families. These notes supply the contact calculations under their stated local inputs. The independent formula checks [joint22.py](six/joint22.py) and [joint.py](six/joint.py) compare all 50 signatures without opening the archived tables. We retain the corrected determinant-one action twisted by the residue character on the twelve nonbinary interior families of [S6q-nonbinary](../companion/supplement/S6q-nonbinary.md) and the corrected octic phases of [S6r-octic](../companion/supplement/S6r-octic.md). The same notes give the asserted stabilizers. Under the cited local inputs the finite matching and extension to all twists follow.

Indeed centered twists $z\in\mu_8$ act by $z^6$ on $W$ and by $z^{s_j}$ on each quartic root of pair Swan $s_j$. At torsion two the four lifts over $W^4$ are distinguished by $W$. At torsion one, the first odd $s_j$ distinguishes the two lifts over a fixed $W$, since the remaining sign reverses this root. The recorded pivot square and ratios therefore recover the whole tuple. The equality of stabilizers gives the extension to unramified twists. Distinct seven-test records separate the constructed centered classes. The ground break-one twist then gives the corresponding scalar families in [the rank-eight assembly](../paper/assembly8.tex).

We reran the four archived Python drivers with assertions enabled in a fresh copy of the supplement. All passed. The additional [independent exponent check](six/check.py) uses the three archived tables directly, without importing the drivers. It checks the two sign identities and cubic square, recomputes all 392 normalized expressions from the 504 centered records, checks the 70 orbits of length four and 28 of length eight, and recovers every omitted column of test data from the seven specified factors. It checks a finite implication on the supplied data. Neither replay establishes that the local integrals or the Fourier inputs have been evaluated correctly on those models.

~~~text
python -B closure/six/check.py
~~~



