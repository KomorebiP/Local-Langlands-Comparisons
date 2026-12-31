# Reducing lower tests to level-one tests in the opposite direction

30 December 2026 · Uniform argument for review

This is a second route to the lower comparison in [S7-fourier §6](S7-fourier.md). It dispenses with the special octic calculations. The important simplification is to compare each test with a tame representation chosen to have the same behavior at the **other** puncture of the curve. I use the stationary phase, product formula and split integral inputs of [S7-fourier](S7-fourier.md) and [S7-upper](S7-upper.md).

## 1. The proposed result

Take $F=\mathbf F_2((t))$, $n=2b\ge2$, and Swan $n-1$. Use the ordinary pair. I assume the smaller ranks $m\le b$ have specified arithmetic and split partners preserving rank, Swan, determinant and standard roots, with the following two compatibilities.

1. For $0<\mathrm{Sw}(Y)<m$, the partners give equal factors against unramified inductions of lines with regular leading digit of level one, in degrees at most $\lfloor m/2\rfloor$.
2. At level one the leading digits, including their multiplicities, match as in §5 below. This includes the detectors used in the first compatibility.

Under these assumptions I obtain a bijection in this rank and Swan, preserving standard roots, center and **all** factors against the smaller tests, with no conductor bound on the tests. It commutes with unramified twists. These inputs are available for $b\le7$ using [Through-seven](Through-seven.md), as explained in §5. This gives in particular ranks $8,10,12,14$ at Swans $7,9,11,13$, respectively, over this field. The conditional formula applies at all even ranks. It does not supply the two smaller-rank hypotheses in unlimited ranks.

Preservation of standard roots is used when undoing the normalization by $W(Y)^n$ and in (2). For example at $n=8$, shifting only rank-three Swan-four partners by a fixed unramified character of order three preserves the two numbered conditions and the determinants. It multiplies $W(Y)^8$ by $\zeta_3^{32}\ne1$. This illustrates the need for a normalization input.

The split label $H$ and arithmetic label $H$ are the ones in [S7-upper](S7-upper.md) and [S7-fourier](S7-fourier.md). Both are primitive characters of $G_n$. Write
$$
 A_*(T)=1+a_1T+\cdots+a_{b-1}T^{b-1}
$$
for the polynomial read by $H(1+T^j)=(-1)^{a_{n-1-j}}$ for $b\le j<n$, $a_0=1$. I use $A$ without a subscript for the Fourier input line. For a lower test of positive level $y=w/m<1$, let $Y$ denote either the arithmetic object or its split partner in the respective formulas. Center the test to have trivial determinant or central character. Such centering is possible since its level is below one and the residue field is binary. Unramified variation restores arbitrary lifts. Write $X$ for the large row. The identity to prove on both sides is
$$
 \frac{W(X\times Y)}{W(X)^m}=H_Y(A_*) .                            \tag{1}
$$
Here $H_Y$ is the character of $G_m$ read by the level-one tests on $Y$ described next. Use tensor product in the arithmetic formula. All unit polynomials have constant term one.

## 2. An absolute formula on the arithmetic side

Use $t=1/x$ at infinity and the notation $K=\mathcal F(A)$ of [S7-fourier](S7-fourier.md). Extend $Y$ by Katz to the punctured $x$-line, tame at zero. Since the extension comes by retraction, $\det Y=1$ everywhere. Choose a tame sheaf $T_0$ on this line with the same local representation at zero. Indeed the tame fundamental group of the punctured line is the tame decomposition group at zero, by the Kummer covers over the algebraic closure and the split Frobenius action. We can use finite-image lifts. Its determinant is one, and it is tame at infinity. Extend both by zero to the affine line. Write
$$
 B=\mathcal F(Y),\qquad B'=\mathcal F(T_0),\qquad
 \Delta=\det(B|_{\mathbf G_m})/\det(B'|_{\mathbf G_m}).
$$
Both transforms are lisse of rank $m$ on the punctured line, since the input breaks at infinity are below one. Their representations at infinity are identical by [stationary phase](https://web.math.princeton.edu/~nmk/old/travlaumon.pdf#page=11). The finite puncture at zero contributes the same summand, and no slope greater than one is present at infinity. In particular $\Delta$ is locally trivial at infinity, **including Frobenius**. Global reciprocity on the rational function $u$ implies $\Delta_0(u)=1$. Here subscript zero on a determinant line means the generic local character. On units at zero,
$$
 \Delta_0|_{O^\times}=\det N|_{O^\times},\qquad
 N=\mathcal F^{(\infty,0)}(Y_\infty).
$$
Indeed the constant stalk pieces have trivial inertia, and the local transform of the tame comparison is tame. A tame determinant on binary units is trivial. Now $\dim N=m-w$ and its slope is $w/(m-w)\le m-1$. In particular $\Delta_0^{-1}$ on the principal units defines a character $H_Y$ of $G_m$.

For any nonzero closed point $d$ on the output line set
$$
 f_d(T)=\prod_{i=0}^{f-1}(1-T/d^{2^i}),\qquad f=[k(d):\mathbf F_2].
$$
Global reciprocity as in [S7-fourier (1)](S7-fourier.md) gives $\Delta(d)=H_Y(f_d)$. This is also the quotient
$$
 H_Y(f_d)=\frac{W_F(Y\otimes L_d)}{W_F(L_d)^m},                    \tag{2}
$$
where $L_d$ is unramified induction from degree $f$ of the linear Artin–Schreier character of digit $d$. To see this, take determinants of the two output stalks at $d$. They are the determinants on compactly supported degree-one cohomology after twisting the two inputs over $k(d)$ by the same linear character. Both twisted inputs have Swan $m$ at infinity and identical behavior at zero. The product formula gives the quotient of their local roots at infinity with no determinant or sign correction. The tame test $T_0$ there gives just the $m$th power of the line root by strict twisting and trivial determinant. Induction in dimension zero gives (2). This argument works also when $d$ is not binary, since the tame comparison is chosen over the ground field before extending constants.

Compute (1) on the arithmetic side by comparing $K\otimes Y$ with $K\otimes T_0$. At zero the inputs in this comparison agree. The pair Swans at infinity are both $m(n-1)$, because $1-y\ge1/m>1/n$. The centering scalar on $K$ therefore cancels. The tame denominator is $W(X)^m$ by strict twisting. By Fubini the quotient is
$$
                     D\big(A\otimes (B-B')\big).
$$
Only the point zero contributes to its product formula. At infinity the transforms agree, and away from zero they are lisse. At zero the actual stalk of the product vanishes because $A$ has zero stalk. The generic virtual difference has rank zero, determinant $\Delta_0$, and breaks at most $m-1$. In particular
$$
                        2(m-1)\le n-2<n-1.
$$
Apply [Deligne–Henniart 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) against the line of break $n-1$. For the constant-coefficient sign the linearizing element is $u^{-(n-1)} A_*(u)$ by the high digits of $H^{-1}$. Indeed on $1+u^bQ$ the sign is $(-1)^{[u^{b-1}]A_* Q}$. Changing to the differential $\mathrm du$ multiplies the element by a power of $u$, of no effect because $\Delta_0(u)=1$. Thus the value is $\Delta_0(A_*^{-1})=H_Y(A_*)$. This proves (1) absolutely. All differences used here have zero Euler characteristic. In particular no undetermined sign from the global determinant convention remains.

## 3. The same formula on the split side

Write $D$ for the **ordinary** parameter of the smaller row, with multiplicity, $P_D(Z)=Z^m+\sum_{j=1}^m d_j Z^{m-j}$. In the binary equal-characteristic field the additive negatives of the parameters coincide with the originals. The character on the dual field units is the inverse character. Write $\theta_D$ for the diagonal evaluation of the ordinary simple character on simultaneous field principal units. In case of multiplicity this includes the product over the copies. Define
$$
 H_Y(f)=\theta_D(f(tD))^{-1}
          (-1)^{\sum_{j=2}^m\overline{t^{j-1}d_j}\,p_{j-1}(f)},
 \qquad \sum p_i(f)T^i=-Tf'/f.                                    \tag{3}
$$
The substitution in the first factor uses the actual field parameter on each copy. Since $m(1-y)\ge1>y$, it factors through $G_m$. For the level-one tests $L_d$ the quotient (2) on the split side is (3) at $f_d$. This is [S7-upper §3](S7-upper.md) with the first level changed from $(n-1)/n$ to $y<1$, and rank from $n$ to $m$. The coefficient bound is still $v(d_j)\ge1-j$. For a repeated type the full polynomial companion must be used for the graph, but the forward translation of the principal unit acts by the diagonal character by [R 18.18(ii), pp. 128–129](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=128). The lower increments are strict at the initial scalar cut $y$ and transport to that strict evaluation, as in [S6p-upper-matrix §1.1](S6p-upper-matrix.md). Thus this calculation needs no coprimality on $m,w$.

For (1) put the smaller row in the first slot and the dual of the large row in the second. Smooth Rankin–Selberg factors for the ordinary pair are symmetric. Use the same depth-zero reference with trivial center in place of the first row. Write $s=1-1/n$. On the meeting powers bases the companion difference from the nilpotent reference has shift at least
$$
 \min_{1\le j\le m}\big((j-1)s+v(d_j)\big)\ge -(m-1)/n>-s/2 .
$$
This strict inequality is enough in [Separated §§3–4](Separated.md). The difference pairs trivially with every weak increment and with the graph term. Lower triangular increments transport to strictly above the initial half cut as $y<s$. The reverse displacement has shift $>s/2$. In particular all the quadratic terms in that translation are invisible. This comparison also works with the full companion for a repeated smaller type.

Use $x^n=t A_*(x)$ and $B=x/t$ for the large field parameter. One may add $x^{n-1}$ to $A_*$ for separability, since the extra term is invisible in both actions below. The forward translation, after removing the scalar, is
$$
                   A_*(tD)-t^{-1}(tD)^n.
$$
The second term has shift $n(1-y)-1\ge1>y$. The possible added monomial has shift $(n-1)(1-y)>y$. Hence the forward value is the first factor of (3). The reverse trace after the monic frame cancellation is the sign of
$$
                  \sum_{j=2}^m d_j t^{j-1}\operatorname{tr}(x^{1-j}).
$$
The reciprocal polynomial $\det(1-Tx^{-1})=A_*(T)-T^n/t$ shows by logarithmic differentiation that the traces through $j-1<m$ are integral with residues $p_{j-1}(A_*)$. Thus the sign is exactly the second factor of (3). This proves (1).

By [S7-upper §4](S7-upper.md) the polynomials $f_d$ of degrees at most $\lfloor m/2\rfloor$ generate $G_m$. The first compatibility in §1 identifies (2) and (3) on those generators. Consequently both versions of (1) agree on every $A_*$. For $m=1$ there is no positive level below one. A tame test of any smaller rank gives one after normalization on both sides by tame replacement.

## 4. Standards and choice of lift

For even $n$ the coefficient computation [S7-fourier (9)](S7-fourier.md) has the following uniform form. The leading coefficient of the degree-$(n-1)$ Euler polynomial is the sum of $H(f)$ over polynomials $f$ of degree $n-1$ with constant term one. Write $f=P+T^b Q$, with both degrees below $b$, $P(0)=1$ and $[T^{b-1}]Q=1$. Its summand is
$$
                  H(P)(-1)^{[T^{b-1}](A_* Q/P)}.
$$
Summing over the remaining $b-1$ digits of $Q$ gives zero unless $P=A_*$ and gives $-2^{b-1}H(A_*)$ for that $P$. Since $n-1$ is odd this proves $\alpha=H(A_*)$. By [S7-fourier (4)](S7-fourier.md), $W(X)^n=\alpha$.

In (2) of [S7-upper](S7-upper.md) the derivative sign at $A_*$ is trivial. Its exponent is the coefficient of $T^{n-1}$ in $-T A_*'$. Thus $H(A_*)=\theta(A_*(x))^{-1}$. On the split side the strict Godement–Jacquet integral at the odd index $n-1$ gives $W=\psi(\operatorname{tr}B)\Lambda(B)^{-1}$ just as in [S7-matrix §2](S7-matrix.md). Explicitly the inverse strict character on $1+\mathfrak P^b$ has Fourier support $B+\mathfrak P^{1-b}=B(1+\mathfrak P^b)$, the strict factors cancel there, and the remaining positive normalization is one by unitarity. The extended type is a character at this odd index and multiplicity one. Taking the $n$th power removes the sign and gives $\theta(A_*(x))^{-1}$ by centering. If the separable term was added, its extra factor on the field units is invisible since the value on $1+x^{n-1}$ is $\psi_k(n)=1$.

The standard powers therefore agree. There are $n$ possible centered twists, separated by their $(n-1)$st powers, so standard-root matching selects each lift uniquely. The prescription extends to arbitrary unramified twists independently of the centering choice.

## 5. Level one and the lower inputs

For a level-one arithmetic test of rank $m$, the digits of [S7-fourier (5)](S7-fourier.md) account for all $m$ dimensions. One way to see this without restrictions on $m$ is to invert the Fourier transform there. The finite-point contributions, with their punctual corrections, are exactly the sectors with a specified linear character and slopes below one after removing it. The infinity-to-infinity term has slopes greater than one. There is no zero sector since the test is pure of slope one. The decomposition into characters of the last group is permuted transitively by Frobenius by irreducibility, as the distinct linear digits stay distinct on that group and are fixed by inertia. There is thus a single Frobenius orbit of length $f$ with multiplicity $m/f$.

The next two paragraphs verify the second compatibility using the proposed lower maps. In the first case this uses their **equal-level** comparison at ranks $m,f$, beyond the first compatibility alone.

If $f<m$, the inducing rank $f$ of the linear detector is at most $m/2$. Pair with the unramified induction of the line of inverse character in this orbit. In binary characteristic the leading digit is unchanged on inversion. The arithmetic pair Swan is strictly smaller than $mf$, by loss of the last action on the common sector. If the leading orbit of the split partner were different, the scalar initial polynomials would be coprime, giving pair Swan $mf$ by the unequal initial classes formula of [Ueda R §§5–7](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=25). Thus the smaller comparison suffices to identify the orbit. Its multiplicity is forced by the rank since the initial field digits are conjugates with common multiplicity.

If $f=m$, the stabilizer of one digit is the unramified subgroup of index $m$ and its space has dimension one. The parameter is induced from a line with regular leading digit. The lower maps need to match such inductions to the split orbit specified by that digit. This holds by the wild-degree-one construction of [Ueda R §§13, 17, 21](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=76) and [Ueda Q (1.1.3)](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf#page=36) as used in [Through-seven](Through-seven.md). The simple character of the line on $1+t O$ is the trace of the leading digit times the residue increment. Unramified algebraic induction takes its conjugates, and the unramified correction does not change these values. The same identification supplies the split detector in the preceding paragraph and in (2).

Consequently, for ranks through seven the half-rank comparisons and wild-degree-one identification of that lower construction imply both hypotheses in §1. By [S7-fourier (6)](S7-fourier.md) and [S7-upper (1)](S7-upper.md) all level-one and higher tests agree. All lower tests were just treated. For $m\le b$ equality of levels with $(n-1)/n$ is impossible. The Euler factors are one, the pair Swan is $\max((n-1)m,nw)$ and the ordinary conductor adds $nm$. This restores the full epsilon factors, including arbitrary unramified shifts and changes of additive character by the determinant law. This comparison fixes a uniformizer and uses the indicated lower partners. It does not establish the collection of maps in all ranks, all conductors and all fields required in Ueda's reduction.
