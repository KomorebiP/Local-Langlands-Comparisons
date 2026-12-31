# The arithmetic Swan-nine calculation in equal characteristic

We work over $F=\mathbf F_2((t))$ with geometric reciprocity and the additive sign $\psi(z)=(-1)^{[t^0]z}$. In this note the coordinate $u$ is a uniformizer on the transformed side **at infinity**. For a Weil representation $D$ we write $\delta_D$ for the phase of its determinant at the indicated uniformizer and $W(D)$ for the phase of its central epsilon factor. We first work with unitary inputs. Positive real twists have no effect on any phase below. We write $XY$ for $X\otimes Y$.

## 1. Fourier identities above one

Let $X$ be irreducible of rank $n$ and Swan $j>n$. Put
$$
 V=\mathcal F^{(\infty,\infty)}X,\qquad r=j-n,\qquad
 H_X=(\det V)^{-1}|_{1+u\mathbf F_2[[u]]}.
$$
The local transform is taken with kernel $\mathcal L_\psi(xv)$ in the coordinates $t=1/x,\ u=1/v$, with the nontrivial binary residue character in the kernel. It preserves the Swan, sends $X$ to an irreducible of rank $r$, and is involutive up to a Tate twist. In particular it preserves the unramified twist action. We claim
$$
 \boxed{\delta_V=(-1)^r W(X)/\delta_X,\qquad W(V)=(-1)^j W(X).} \tag{1}
$$
For $Y$ irreducible of rank $m$ and Swan $w>m$, write $N=\mathcal F^{(\infty,\infty)}Y,\ s=w-m$. If the slopes of $X,Y$ differ, then
$$
 \boxed{W(XY)=\delta_Y^j\delta_X^w W(X)^{-s}W(Y)^{-r} W(VN).} \tag{2}
$$
All the pairs used in (2) have different slopes in each slot, so that no Euler factor remains.

**Proof.** Use [Katz's canonical extension](https://www.numdam.org/article/AIF_1986__36_4_69_0.pdf), [Laumon's stationary phase in Katz, Theorems 2, 3 and 8, Remark 9, Proposition 12, Theorem 17 and formula (15)](https://web.math.princeton.edu/~nmk/old/travlaumon.pdf#page=12), and [the local constants and product formula in Lafforgue, VI.6–8](https://www.laurentlafforgue.org/math/fulltext.pdf#page=155). Only these geometric and local facts enter. For the sheaf construction one can first shift each irreducible to finite image. A power of Frobenius centralizes the finite inertia image and acts by a scalar. Constant twists pass through Fourier transformation by the projection formula. We use the Fourier shift $[1]$, discarding positive absolute values.

Use $dx/x$ and $dv/v$ in the two product formulas. At zero and infinity they give the chosen constant-coefficient signs since $-1=1$ in the residue field. Write $e$ for the phase of the factor with extension by zero. It is $W$ on a representation with no inertia invariants. In this normalization the unramified twist exponent for $e$ is the Swan, so for a tame representation $e$ depends only on the inertia class. Indeed after semisimplification the tame irreducibles with any fixed orbit of inertia characters differ just by unramified twist. An unramified space of dimension $d$ has $e=(-1)^d$. At a point with a nonzero stalk the product for the generic restrictions must be divided by the determinant of minus Frobenius on the stalk, interpreted in the Grothendieck group. This follows by the localization triangle.

Extend $X$ to the punctured line, tame at zero with germ $T$, then by zero at the origin. By reciprocity on $x$, $\delta_T=\delta_X$. The full Fourier transform $\widehat X$ is lisse on the affine line, of rank $j$, since linear twists leave the slopes at infinity unchanged. At infinity it has germ $V+T'$ where $T'=\mathcal F^{(0,\infty)}T$ is tame of rank $n$. In the coordinate $u$, $T'$ has the same tame inertia characters as $T$ in the coordinate $x$. Indeed after adjoining constants a Kummer character transforms to its inverse on $v$ by scaling $x$, and replacing $v$ by $1/u$ inverts it again. A trivial inertia constituent contributes a trivial inertia character. In particular $e(T')=e(T)$. Theorem 17 with differential $dx$ at zero gives
$$
 \delta_{T'}=(-1)^n e(T)\delta_X,
$$
since $dx$ scales the character for $dx/x$ by $x$.

Let $c$ be the phase of the determinant of Frobenius on $\widehat X(0)=R\Gamma_c(\mathbf G_m,X)[1]$. The product formula and reciprocity on $v$ give
$$
 (-1)^j c=W(X)e(T),\qquad c=\delta_V\delta_{T'}.
$$
The first identity uses the shift by one, and the second uses lissity at all finite points. This proves the first part of (1). Apply it again to $V$ and use local Fourier involution to get the second part.

For $Y$ write $U,U',d$ in place of $T,T',c$. Fourier inversion and Fubini identify the compact complexes on the affine lines for $XY$ and $\widehat X\widehat Y$ up to a Tate twist. The two shifts cancel the shift $[-2]$ from the sum-zero diagonal, which here is the diagonal. The original product has phase $W(XY)e(TU)$. The transformed product at zero has phase $c^{-w}d^{-j}$, since $e$ of the unramified generic germ is $(-1)^{jw}$ and its actual stalk contributes the divisor $(-1)^{jw}c^w d^j$. At infinity the product is
$$
 W(VN)\, W(V)^m\delta_{U'}^j\,
              W(N)^n\delta_{T'}^w\, e(T'U').
$$
For the two mixed terms use [Deligne–Henniart, Theorem 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) for a tame virtual difference of rank zero and trivial determinant, removing the remaining unramified determinant separately. All tame determinants are unramified over the binary field. Now $e(T'U')=e(TU)$ by the same inertia calculation. Substituting $\delta_{T'}/c=\delta_V^{-1}$, $\delta_{U'}/d=\delta_N^{-1}$ and (1) gives (2). The two sign exponents have sum $jm+wn+sj+rw=2jw$.

## 2. The unit character from lower probes

For an irreducible test $Y$ of slope at most one, let $m_d$ for a geometric digit $d$ be the dimension of the part whose slope becomes strictly less than one after twisting by $\mathcal L_\psi(d\cdot x)$. The nonzero digits are counted individually over the algebraic closure of the constant field. Use the **ordinary** polynomial
$$
 f_Y(u)=\prod_{d\ne0}(1+du)^{m_d}.
$$
When $Y$ has slope less than one this equals one. Then
$$
 \boxed{ W(XY)=W(X)^m\delta_Y^j H_X(f_Y).} \tag{3}
$$
In particular (3) applies with any high representation in the first slot, including $Y$ from (2), to extract the determinant of its transform on units.

**Proof.** Extend the lower test to the punctured line as before. Choose a globally tame sheaf $U$ with the same germ as $Y$ at zero, including Frobenius. This is possible since the tame fundamental group of the punctured line is the tame decomposition group there by the Kummer description. Extend both by zero and put $B=Y-U$. At infinity the prime determinant of $U$ is $\delta_Y$ by global reciprocity. The original product for $XB$ has phase $W(XY)/(W(X)^m\delta_Y^j)$ by tame twisting. On the other line $\widehat B$ has zero germ at infinity since the zero germs cancel and neither input has slopes above one. It has virtual generic rank zero. Its own product has phase one by Fourier inversion at the vanishing input stalk at zero.

At a finite geometric point $d$ the exponent by which the determinant of a lisse tensor factor contributes to the local product for $\widehat B$ is
$$
 h_d=m_d-m\,{\bf 1}_{d=0}.
$$
Indeed for a generic rank-zero complex this exponent is the Swan minus the actual stalk rank. Translate the point to zero, twisting the inputs by the indicated linear character. By [Katz, Theorem 10, Lemma 11, Proposition 12 and Theorem 13](https://web.math.princeton.edu/~nmk/old/travlaumon.pdf#page=14), the difference between the generic germ and stalk in the Grothendieck group is the local transform from infinity to zero. It is zero on slopes at least one. On a piece of rank $b$ and Swan $a<b$ it has rank $b-a$ and Swan $a$, including the tame case. Its rank plus Swan is $b$. Subtract the corresponding contribution for $U$, which drops only at zero. This proves the formula. Moreover $\sum_d h_d=0$ geometrically by Grothendieck–Ogg–Shafarevich, since the compact complex of $\widehat B$ vanishes and its germ at infinity is zero.

Tensor now by the lisse $\widehat X$. The factors of $\widehat B$ raised to power $j$ cancel globally. At a nonzero closed point with orbit of length $f$ the remaining determinant, after using the sum-zero identity to incorporate the origin, is
$$
 \left(\frac{\operatorname{ph}\det(\mathrm{Fr}_d\mid\widehat X(d))}
                   {c^{\,f}}\right)^{m_d}.
$$
Apply reciprocity for $\det\widehat X$ to the rational function $\prod_\sigma(v-d^\sigma)/v^f$, with $\sigma$ running over the distinct conjugates. It is the polynomial $\prod_\sigma(1+d^\sigma u)$ at infinity. The tame summand $T'$ has trivial determinant on principal units, so the ratio inside parentheses is $H_X(\prod_\sigma(1+d^\sigma u))$. This proves (3).

For explicit probes use the unramified induction $P_d$ of the prime-one line $\xi_d$ of break one over the unramified extension of degree $f$, with nonzero digit $d$ of degree $f$. On $1+t z$ its value is $(-1)^{\operatorname{Tr}(d\bar z)}$. This is the local germ of the linear Artin–Schreier sheaf by the residue pairing. It has value one on $t$. The orbit has length $f$ and $\delta_{P_d}=(-1)^{f-1}$. Thus
$$
 H_X\!\left(\prod_\sigma (1+d^\sigma u)\right)=
 \frac{ W(X P_d)}{(-1)^{j(f-1)} W(X)^f}.
 \tag{4}
$$
The exponent $j(f-1)$ is essential for a quadratic or quartic probe at odd Swan.

## 3. The rank-eight Swan-nine parameters

Set $n=8,\ j=9$. Now $V$ is a line of break nine. Conversely every such line gives an irreducible $X$ by local Fourier inversion. Write
$$
 G_{10}=(1+u\mathbf F_2[[u]])/(1+u^{10}\mathbf F_2[[u]]),\qquad
 g_i=1+u^i,\qquad H=H_X.
$$
The primitive characters $H$ satisfy $H(g_9)=-1$. Their values on $g_i$ for $5\le i\le9$ define a polynomial
$$
 A=1+a_1u+a_2u^2+a_3u^3+a_4u^4,\qquad
 H(g_i)=(-1)^{a_{9-i}},\qquad a_0=1 .
$$
Equivalently $V(1+z)=\psi(u^{-9}Az)$ on $z\in u^5\mathbf F_2[[u]]$, using the constant-coefficient sign in $u$. This follows since this part of the unit group is additive modulo $u^{10}$.

The prime and standard phase relation and the central character on units are
$$
 \boxed{W(X)^8=\delta_X^9 H(A)^{-1},\qquad
            (\det X)(1+t)=(-1)^{a_1}.} \tag{5}
$$
In fact the normalized Tate sum for $V$ is
$$
 W(V)=\frac{\delta_V^9}{32}
 \sum_{P,Q} H(P(1+u^5 Q))\,\psi(u^{-9}P(1+u^5 Q)),
$$
where $P(0)=1$ and $P,Q$ range over binary polynomials of degree at most four. The sum over $Q$ is zero unless $P=A$, when it gives $32$. Hence $W(V)=\delta_V^9 H(A)$, giving the first identity by (1). For the second apply (3) to $V$ and the binary prime-one break-one line $\xi_1$ on the transformed field. The ratio $W(V\xi_1)/W(V)$ equals $(\det X)(1+t)^{-1}$ by involution. In the Tate sum the stationary polynomial stays $A$ and the extra factor is $\xi_1(A)^{-1}=(-1)^{a_1}$. The determinant is trivial on $1+t^2\mathbf F_2[[t]]$ by integrality of its break and the bound $9/8$.

The generators $g_1,g_3,g_5,g_7,g_9$ have orders $16,4,2,2,2$. Successive squares give each degree one through nine exactly once, proving the direct product decomposition. There are $256$ primitive characters and thus $256$ unramified families. For $\delta_X=1$ there are eight choices of the phase in (5), each realized by prescribing $\delta_V=-W(X)$, by (1) and the Tate sum. This gives $2,048$ centered classes. The unramified stabilizer is trivial since the local transform is a line. The slope $9/8$ cannot be lowered by any character twist, since breaks of characters are integral.

Four regular probes in (4) determine $H$. Their polynomials are
$$
 p_1=1+u,\quad p_2=1+u+u^2,\quad
 p_3=1+u+u^3,\quad p_3'=1+u^2+u^3.
$$
They are irreducible over the binary field by excluding linear roots for degrees two and three. In $G_{10}$ one has
$$
 p_2 g_1=g_3,\qquad
 p_3 g_1g_2g_3g_5g_8g_9=1,\qquad
 p_3p_3'g_1=g_7.
$$
This determines the four free generators in order because $g_{2i}=g_i^2$ and the last generator has prescribed sign. The standard phase picks the lift once the prime determinant is fixed.

## 4. All higher tests through rank four

Fix $m\le4,\ w>m$ and put $H_Y=(\det N)^{-1}$ on principal units, with $N,s$ as in §1. Then
$$
 \boxed{
 W(XY)=\delta_X^w W(Y)^8 H_Y(A)
 \begin{cases}
 H_X(g_4)H_Y(g_4), &(m,w)=(4,5),\\
 1, &\text{otherwise}.
 \end{cases}} \tag{6}
$$
The unit character $H_Y$ is completely determined by the standard root and the two lower probes $p_1,p_2$ from (4) applied to $Y$, together with its known value on $g_5$. Indeed $N$ has slope $w/s=1+m/s\le5$, with equality only when $(m,w)=(4,5)$. By the integral break bound $H_Y$ factors through units modulo $u^6$. Its value on $g_5$ is $-1$ in the exceptional case because $N$ is then a line of break five, and $+1$ otherwise. The other generators modulo $u^6$ are $g_1,g_3$. One may therefore recover $H_Y$ using the lower pair correspondence, without querying any additional rank-eight factors.

For the proof, outside the exception $w/s\le4<9/2$. Strict twisting by the line $V$ gives
$$
 W(VN)=W(V)^s(\det N)(u^9/A)
       =W(V)^s\delta_N^9 H_Y(A)
$$
on taking phases. Indeed [Deligne–Henniart, Theorem 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) gives trivial correction for the virtual difference $N-\det N-(s-1)\mathbf 1$ of rank zero and trivial determinant. The line $\det N$ is trivial on $1+u^5\mathbf F_2[[u]]$, so the Tate sum for $V\det N$ retains the stationary polynomial $A$. Substitution in (2) and (1) cancels both signs and gives the stated answer.

For $(m,w)=(4,5)$ the second transform $N$ is a line of break five. On $1+u^5Q$ it contributes the sign $(-1)^{Q(0)}$. The stationary polynomial in the Tate sum for $VN$ is therefore $A'=A+u^4$. As before there is no residual additive phase on $A'$. Dividing by the preceding strict expression gives the correction
$$
 H_X(1+u^4/A)\,H_Y(1+u^4/A).
$$
To reduce this, put $R=(1+u^4/A)/(1+u^4)$. It belongs to $1+u^5\mathbf F_2[[u]]$, where
$$
 [u^9]\big(A(R-1)\big)=[u^5]\big((1-A)/(1+u^4)\big)=a_1,\qquad
 [u^5]\big(R-1\big)=a_1 .
$$
The notation in the middle means the coefficient of the entire quotient. Thus $H_X(R)=H_Y(R)=(-1)^{a_1}$ and they cancel. This proves (6).

For every irreducible test of rank at most four the two original slopes are distinct. The pair Swan is $9m$ at or below level one and $8w$ above it. The tensor and dual have no inertia invariants. The phase, Swan and unramified twist law therefore recover the full epsilon and gamma functions. In applying these formulas to nonunitary twists the determinant **phases** in the displayed identities are replaced in the full epsilon functions by the ordinary unramified multipliers with the stated Swan exponents.

## 5. Transfer when the absolute ramification index is at least two

We now let $F$ have characteristic zero, residue field of order two and $v_F(2)\ge2$. Write $F_0=\mathbf F_2((t_0))$. Match triples to length two via the primes, and match additive characters on $\mathfrak p^{-1}/\mathfrak p$. This means choosing $\psi(1/t)=1$ in addition to the residue sign, possible since $2/t\in\mathfrak p$. An arbitrary nontrivial additive character is then recovered by the determinant law. By [Česnavičius–Imai, §2, in particular Proposition 2.11](https://arxiv.org/pdf/1504.02546#page=4), $X$ corresponds at length two to $X_0$ with the same rank and Swan. Transport its label $H$ from $X_0$. The prime value and unit determinant in (5) agree by reciprocity for the triples, and all pairs below level two transfer directly, with the original test and tensor product inside that category. This applies also to every lower probe in (4). In particular, for $1<y<2$ use (6) with $H_Y$ read by lower pairs. Neither $V$ nor $N$ is assumed to transfer.

For any $A$ as in §3 put $k=\deg A$. Let $L_A$ be the sum of the unramified digit inductions in (4) attached to the irreducible factors of $A$, repeated according to multiplicity and shifted to have prime determinant one. The empty sum is allowed. These have the same normalization as [Higher](Higher.md). In particular $\det L_A$ has value $(-1)^{a_1}$ on $1+t$, by the determinant formula for induction and the trace of the sum of the digits. Fix $\delta_X=1$ for unitary $X$, and form
$$
 D=X-L_A-(8-k)\mathbf 1.
$$
This virtual class has rank zero, determinant one, and slopes strictly below two. Its length-two correspondent $D_0$ has
$$
 W(D_0Y_0)=1
 \quad\text{for every irreducible }Y_0\text{ of slope at least two, in every rank}. \tag{7}
$$
Indeed (2) holds without a test-rank restriction. The transformed test now has slope at most two, so the strict part of the proof of (6) applies unchanged. Formula (3) applied to the high test and each prime-normalized probe gives $W(L_{A,0}Y_0)/W(Y_0)^k=H_{Y_0}(A)$, proving (7).

### Precision in an arbitrary extension

We give the details of the length-two version of [the restriction lemma](../workclose/Restriction.tex). For $E/F$ finite separable with ramification index $e$, write $\Psi_{E/F}$ for the change of upper index on restriction. In $E_0=k_E((s_0))$ send $t_0$ to the series matching the expansion of $t$ in a prime $s$ of $E$ through degree $3e-1$, and choose a separable tail, for example the single term $s_0^{4e+1}$. This gives ramification index $e$. Since $v_E(2)\ge2e$, the length-$2e$ triples of $E,E_0$ match. We claim that restriction of every finite quotient killing $G_F^2$ agrees on these triples and that
$$
 \Psi_{E/F}(2)=\Psi_{E_0/F_0}(2). \tag{8}
$$
Here $G_F^x$ denotes the upper ramification group. For a finite Galois quotient field $M/F$ killing $G_F^2$, put $T=ME$, $d=e(M/F)$, $h=e(T/E)$, $a=e(T/M)$, $D'=eh=ad$. The two allowed Galois comparisons are $M/F$ at length two and $T/E$ at length $2e$, since $\Psi_{E/F}(2)\le2e$. We use the same close-fields inputs as in the restriction lemma, including [Aubert–Varma, Remark 2.2.1(ii)](https://arxiv.org/pdf/2401.08306). The triples upstairs have lengths $2d,2D'$ and action equivariance to lengths $b_M=\Psi_{M/F}(2), b_T=\Psi_{T/E}(2e)$. The derivative calculation there integrates on $[0,2]$ instead of $[0,1]$ and gives $b_T\ge a b_M$, since $G_E^{ex}\subset G_F^x$ throughout. Explicitly,
$$
 \frac{b_T}{eh}
  =\int_0^2 \frac{dx}{|\operatorname{im}(G_E^{ex}\to\operatorname{Gal}(T/E))|}
  \ge\int_0^2\frac{dx}{|\operatorname{im}(G_F^x\to\operatorname{Gal}(M/F))|}
  =\frac{b_M}{d}.
$$
An automorphism of $T$ fixing $E$ is detected by its action on $M$, which proves the inequality of the integrands.

Let $\pi$ be a uniformizer of $M$ with matched Eisenstein equations $f,f_0$ over the unramified parts. The unramified case is immediate on residues. Transport $\pi$ to $\beta$ modulo exponent $2D'+a$ in $T_0$ using the $a$th tensor power of the prime module. The equation divided by the $D'$-th power of a prime $\gamma$ of $T$ transports modulo exponent $2D'$. Indeed $\pi/\gamma^a$ is a unit. The matched Eisenstein equations of $\gamma$ over the unramified parts of $E$ give matching $s/\gamma^h$ at this precision. For $h=1$ use $s$ itself. Consequently $t/\gamma^{D'}$ matches at this precision by the chosen expansion through degree $3e-1$. The coefficients of $(f-X^d)/t$ agree modulo exponent two in the unramified bases. Multiplying back gives valuation at least $3D'$ for $f_0(\beta)$.

Write $\mathfrak d$ for the different exponent of $M_0$ over its unramified base and $\ell$ for the last lower inertia index. Then $b_M=3d-1-\mathfrak d>\ell$ by the last affine segment. A nearest root of $f_0$ has contact with $\beta$ at least $3D'-a\mathfrak d=a(1+b_M)$, since the other contact valuations sum to at most $a\mathfrak d$. This exceeds the largest contact $a(1+\ell)$ between distinct roots. The unique nearest root lies in $T_0$ and embeds $M_0$.

For $\sigma\in\operatorname{Gal}(T/E)$ put $\tau=\sigma|_M$ and denote corresponding automorphisms by subscripts zero. The residue actions agree on $k_M$. The action of $\sigma_0$ on the embedded prime agrees with transported $\sigma\pi$ modulo exponent $\min(a+b_T,a(1+b_M))$ by equivariance for $T/E$ and the nearest-root bound. Expanding $\tau\pi$ through degree $b_M\le2d$ in $\pi$, the length-$b_M$ equivariance for $M/F$ gives the same coefficients for the image of the prime under $\tau_0$. Substitution of the embedded prime gives agreement modulo exponent $a(1+b_M)$, which equals the preceding minimum. Both images are roots of the same residue conjugate of $f_0$ and so agree exactly by root separation. This identifies the restrictions. For $0<x<2$ the inertia index $[I_F:I_E G_F^x]$ is detected on a finite quotient killing $G_F^2$, since the subgroup is open in inertia and contains $G_F^2$. It is preserved by the preceding restriction comparison and preservation of upper numbering, using the comparison also in the opposite direction. Integrating these indices gives (8).

### Descent of the normalized identity

Let $Y$ have slope $y\ge2$. It suffices to take a finite-image twist, since the virtual product has Swan zero. Apply the proof of [induction retaining the last action](../workclose/Restriction.tex) with its actual slope $y$. This expresses $Y$ integrally in terms of $\operatorname{Ind}_{E/F}\eta$ where the inducing line has break $b\ge\Psi_{E/F}(y)\ge\Psi_{E/F}(2)$. Indeed the inducing subgroup contains the final ramification group and each line retains a nontrivial weight there. Induction in dimension zero reduces the assertion to $W_E(D|_E\otimes\eta)=1$. The additive character can be chosen freely because the virtual determinant is trivial.

Use the length-$2e$ comparison just proved. If $b<2e$, transfer the line and the product directly. For $b\ge2e$, match the line on $U^{b-2e+1}/U^{b+1}$ and apply the normalized twist theorem of the illustrated manuscript, Theorem 1.1, at length $2e$. Both cases give
$$
 W_E(D|_E\otimes\eta)
  =W_{F_0}\big(D_0\otimes\operatorname{Ind}_{E_0/F_0}\eta_0\big).
$$
Every constituent of this induction has slope at least two. Otherwise its restriction would have slopes strictly below $\Psi_{E_0/F_0}(2)\le b$ by (8), contrary to Frobenius reciprocity. Thus (7) proves the assertion. In particular, for $y\ge2$ the high-test formula on $F$ is
$$
 \frac{W(XY)}{W(Y)^8}
   =\delta_X^w\frac{W(L_AY)}{W(Y)^k},
$$
where the unramified factor has been restored. This includes equality at two, even though length two alone cannot transfer a test of that slope.

This proof does not cover $v_F(2)=1$. The original representation of slope $9/8$ is outside the length-one comparison.
