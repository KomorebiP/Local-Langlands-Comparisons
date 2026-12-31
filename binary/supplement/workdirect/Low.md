# The six torsion-one families at Swan one, two and three

We give a shorter arithmetic calculation for the small Swan conductors. It uses [Scalar](Scalar.md), (1)–(3) iteratively, and [Smaller](Smaller.md) for the actual lower correspondences. It avoids the deep arithmetic computations in the original third-layer drafts. The split calculation uses the explicit low-index types, Godement–Jacquet and the split arguments of [Ueda R §§5–7, 18.7](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=40). We use no comparison in rank eight as an input.

Write $X$ for the rank-eight entry of Swan $j$, $W=W(X)$ and $Y$ for a test of rank $m\le4$ and Swan $w$. First center both determinants at the prime. For levels below one this makes them trivial since the residue field is binary. Use the constant-term additive sign in equal characteristic, and conductor ideal the maximal ideal in mixed characteristic. The arithmetic calculations below level one take place in equal characteristic by length-one transfer of the **finished** pairs. Internal Fourier transforms need not transfer. We suppress positive real unramified normalizations of their phases.

## 1. The complete low test table

Let $D_i$ be the binary rank-$i$ Swan-one lift with determinant and standard root one. In degree four at Swan two write $B_i$ ($i=0,1,2$) for the three full classes with non-descended affine digit, $B_*$ for the repeated class and $P_4$ for the torsion-one class. See Smaller §6, with the base changed to the binary field. In particular these three kinds have pair Swans $4,2,3$ respectively against $D_2$, so their distinction is preserved by length-one transfer. The counts over the binary base are $(3-1)3/2=3$ full and $(3-1)/2=1$ repeated. Here and below the pair is the ordinary tensor product or ordinary Rankin–Selberg pair.

| $j$ | Parameters for the centered lifts | $W$ |
|---|---|---|
| $1$ | $W^8=1$ | $W$ |
| $2$ | $z^8=-1$ | $-z^2$ |
| $3$ | $u\in\{1,-1,i,-i\}$, $a=[u^2=-1]$, $g=-u^{-1}$, $W^8=u^{3a}$ | $W$ |

For a centered tame test the pair value is $W^m$. For positive $y=w/m<1$ the value is $W(Y)^8$ except for the following entries.

| $j$ | Test | Value |
|---|---|---|
| $2$ | $D_4$ | $z^7$ |
| $3$ | $D_4$ | $W^4$ |
| $3$ | $D_3$ | $gW^3$ |
| $3$ | $D_2$ or $B_i$ | $g^2 W(Y)^8$ |

For a determinant-one translate $D_m\nu_b$ of a displayed test $D_m$, multiply its displayed answer by $b^{s_0}$, where $s_0$ is the pair Swan. For the $B_i$ the expression already uses the chosen test root. Always $s_0=\max(jm,8w)$ except at $j=2,m=4,w=1$, where $s_0=7$. The same exponent restores arbitrary unramified changes on either slot, including tame tests. The Euler factors are one by unequal ranks. Thus these phase and conductor comparisons give equality as functions of $s$ and, by the matched centers, for every additive character.

## 2. Arithmetic by iteration

Write $A'=\mathcal F^{(\infty,0)}A$, identifying the new local field by its binary parameter for the next step. Write $\delta_A$ for the phase of the determinant at the prime. For irreducible $A$ of rank $n$ and $0<h=\mathrm{Sw}(A)<n$, (1) of Scalar gives
$$
 \dim A'=n-h,\qquad \mathrm{Sw}(A')=h,\qquad
 W(A')=(-1)^h W(A),\qquad
 \delta_{A'}=(-1)^{n-h}\delta_A/W(A).
 \tag{1}
$$
The formula allows arbitrary unramified determinants. Indeed a shift by $b$ multiplies $W(A)$ by $b^h$ and $\delta_A$ by $b^n$. Both identities of Scalar (2) also persist without centering when the two slopes are below one, by the Swan identity and unramified equivariance. The formula for $\delta_{A'}$ specifies its prime value even when its unit restriction is nontrivial. Inverting a transform of rank $r$ and Swan $h$ produces rank $r+h$ and Swan $h$ by the local equivalence. Its determinant is unramified. Consequently the prime condition in (1) is sufficient for centering any inverse here. Torsion is unchanged since the equivalence commutes with unramified twists.

For $j=1$ iterate seven times. At step $i$ the rank is $8-i$, the standard phase is $(-1)^iW$ and the prime determinant is $(-1)^iW^{-i}$. The final line of Swan one is $\xi=\xi_1$ times its unramified prime scalar. As $W(\xi)=1$, equality of its phase and prime scalar is exactly $W^8=1$. Conversely each such terminal line inverts to a centered entry. The same calculation in smaller rank or the binary affine classification identifies the $D_m$. For the tests needed below,
$$
 D_2'=\xi\nu_{-1},\qquad D_3'=D_2\nu_{-1},\qquad D_3''=\xi,\qquad
 D_4'=D_3\nu_{-1},\quad D_4''=D_2,\quad D_4'''=\xi\nu_{-1} .
 \tag{2}
$$
These identities are for unitarized transforms. They follow from (1), the single binary Swan-one orbit and the standard exponent one.

For $j=2$ take three steps to $U=X'''$ of rank two and Swan two. At each step $W$ is unchanged and $\delta_{X^{(i)}}=W^{-i}$. Since the torsion order is one, the level-one digit of $U$ is scalar. Its residual rank two below one is still torsion one and therefore has Swan one. Thus $U=\xi D_2\nu_z$. We have $W(D_2\xi)=-1$ by Scalar (3) and the restriction of $D_2'$ to principal units, or by the quadratic companion calculation. Hence $W=-z^2$, $W^{-3}=z^2$, equivalently $z^8=-1$. Conversely these conditions give exactly the eight lifts. Apply Scalar (2) successively with $D_4$ and (2). All three transformed test phases occur to even powers. We obtain
$$
 W(XD_4)=W^3 W(U\xi\nu_{-1})=W^3(-z)=z^7,\qquad
 \mathrm{Sw}(XD_4)=2+2+2+1=7 .
$$
For $D_3$ stop after two steps. The answer is $W^2 W(X''\xi)=W^2\delta_{X''}=1$. Indeed $H_{X''}$ is trivial since $\det U$ is unramified. Here we used the uncentered form of Scalar (3), which contributes $\delta_{X''}$ at a Swan-one line.

For $j=3$ put $V=X'$ of rank five and $Z=X''$ of rank two, both of Swan three. Then
$$
 W(V)=-W,\quad \delta_V=-W^{-1},\qquad
 W(Z)=W,\quad \delta_Z=W^{-2}.
 \tag{3}
$$
The last equality is necessary and sufficient on $Z$ for the centered inverse. Applying Scalar (2) twice and using (2) gives
$$
 W(XD_3)=W^2 W(Z\xi),\qquad W(XD_4)=W^2 W(ZD_2)=W^4.
$$
The last equality uses strict Deligne–Henniart against $D_2-2$ of determinant one, since $1/2<(3/2)/2$. Thus $g=W(Z\xi)/W(Z)$.

### A rank-two determination of the four labels

Work over $\mathbf F_2((t))$. By the quadratic standard correspondence compute on a minimal type of $Z$. For $a=0,1$ put $c=t,1$ respectively, and use
$$
          \pi^2=t(1+c\pi),\qquad p=\pi^{-1},\qquad B=p^3 .
$$
The minimal index is three and the period is two. All such types admit these forms. Indeed in a powers basis $(1,B_0)$ of weights $0,-3/2$ any initial coefficient $B_0$ has determinant of valuation $-3$ and trace of valuation at least $-1$. Set $a=\overline{t\operatorname{tr}B_0}$. The chosen $B$ has the same two leading digits, since $\operatorname{tr}B=c^3+c/t$ and $\det B=t^{-3}$. The companion difference has upper right entry of valuation at least $-2$ and last diagonal entry integral, hence shift at least $-1/2$. This leaves the trace character on $1+\mathfrak P^2$ unchanged, where $\mathfrak P$ is the period-two radical. Indeed the product shift is positive. The two extended groups coincide as well. The quotient of the two elements $t^2B_0,t^2 B$ of shift $1/2$ lies in $1+\mathfrak P^2$. They generate the valuations in their fields, and adding one gives the same generator of the remaining principal-unit quotient modulo $1+\mathfrak P^2$.

Write $\Lambda$ for the field label, $u=\Lambda(1+\pi)$, $x=\Lambda(\pi)$. On $1+\mathfrak P^2$ the character is the trace character at $B$. Thus
$$
 u^2=(-1)^a,\qquad \delta_Z=x^2/u^a,\qquad
 (\det Z)(1+t)=(-1)^a,\qquad W(Z)=-x^3 .
$$
For the first equality use $\operatorname{tr}p=c$. For the second, if $c=t$ then $1+t\pi$ acts trivially because $\operatorname{tr}(tp^2)=tc^2$. For the last two use $\operatorname{tr}B=c^3+c/t$, whose constant term is one in both cases. In the odd-index Godement–Jacquet equation the inverse character on $1+\mathfrak P^2$ gives dual support $B(1+\mathfrak P^2)$ and phase $\psi(\operatorname{tr}B)\Lambda(B)^{-1}$. The two choices of $u$ for each $a$ exhaust the extensions on units, and $x$ can be chosen freely. Condition (3) is exactly $x^8=u^a$.

Twisting by $\xi$ replaces the strict coefficient by $B+t^{-1}$ by determinant linearization. The trace phase is unchanged. Put $T=1+\pi^3/t=1+\pi+c\pi^2$. Then
$$
 \frac{\Lambda(T)}{u}
   =\psi\!\left(\operatorname{tr}\frac{cp}{1+\pi}\right)=(-1)^a,\qquad
 N(T)=1+t(1+c)+t^2c^3 .
$$
Indeed $p/(1+\pi)=p+1+O(\pi)$ and the integral positive powers have trace in the maximal ideal. The norm follows by $\operatorname{tr}\pi^3=t^3c^3+t^2c$. Therefore
$$
 g=\Lambda(T)^{-1}\xi(N(T))^{-1}
   =(-1)^{1+a}u=-u^{-1},\qquad
 g^2=(\det Z)(1+t),\qquad W^8=u^{3a}.
 \tag{4}
$$
This produces all four classes and eight distinct centered lifts in each, since the standard exponent three is prime to eight. It defines the arithmetic match without having to identify a particular inducing presentation of the named octic rows.

### Remaining tests and the boundary at one

Put $N=Y'$ of rank $m-w$, Swan $w$. For $j=1$ it has slope at least $1/3>2/7$, so strict twisting applies against $X'$ of slope $1/7$. For $j=2,3$, after removing the indicated $D_3,D_4$ and translates, $y\ge1/2$ and $N$ has slope at least one. Apply Scalar (3) and its higher-level assertion against $X'$. In all these cases
$$
 W(XY)=W^w W(Y)^j W(N)^{8-j}\delta_{X'}^w\,C
       = W(Y)^8 C .
$$
Indeed the unramified determinant contributes its $w$th power and the two signs cancel by (1). Always $C=1$ except possibly at $y=1/2$ for $j=3$. For $j=2$ the determinant of $X''$ is unramified. For $j=3$, $\det Z$ has break at most one, by integrality and the slope $3/2$ of $Z$. If $d_i$ are the geometric digits of $N$ counted with multiplicities, then
$$
     C=H_{X'}\left(\prod_i(1+T/d_i)\right)
       =(g^2)^{\sum_i d_i^{-1}} .
$$
For $D_2$ the exponent is one. For a quartic $Y$ of Swan two, the two digits coincide, or they are the two nonbinary elements of $\mathbf F_4^\times$. In both cases $\sum_i d_i^{-1}=\sum_i d_i$ in $\mathbf F_2$. The latter digit is read by $\det N$ on $1+t$, hence by $H_Y(1+T)=W(Y\xi)$ in equal characteristic. The split check in §3 below shows it is one as a **digit** exactly for the $B_i$. This uses the lower $(4,1)$ comparison only. The three kinds are intrinsic by the contact conductors in §1, so this distinction transfers without carrying the break-one detector through length one.

For every $j=1,2,3$ the original $H_X$ is trivial at level one, since $X'$ has slope $j/(8-j)<1$ and its determinant is tame. On the split side $tS$ for an original coefficient $S$ has shift $1-j/8>j/8$ and the elementary coefficients of degree $i\ge2$ satisfy $i-1-\lfloor ij/8\rfloor>0$. Thus the principal and logarithmic terms in the boundary character both vanish. This is also immediate from the split bounds below. For tame tests use Deligne–Henniart on the rank-zero difference from $m$ trivial lines after centering.

## 3. A uniform split calculation for the deeper tests

We spell out the exceptions in [Separated §§2–5](../Separated.md) and [S3-shallow §4](../S3-shallow.md). Use the scalar cut $y>b$ where $b$ is the slope of the first slot. Write
$$
 P_A(Z)=Z^n+\sum_{\ell=1}^n a_\ell Z^{n-\ell},
 \qquad P_D(Z)=\sum_{i=0}^m e_i Z^i
$$
for the first coefficient and the **dualized** test, including multiplicity. Thus the target is the ordinary pair. Compare the first companion with the nilpotent degree-$n$ companion of the centered depth-zero reference. Its value is $W(Y)^n$ by the scalar-class case of R Proposition 18.18(iii) and the proof of 18.19. There the simultaneous translation is just a central scalar and has the same action on $n$ trivial lines. The same argument with the slots interchanged handles centered tame tests against a positive-depth row. These uses are within the same zero class. Comparison of $A$ with the reference instead uses the two separate evaluations in R (7.9), (7.12)–(7.13) and their propagation for repetitions on pp. 125–130.

The coefficient bounds are $v(a_\ell)\ge-\lfloor\ell b\rfloor$ and $v(e_i/e_0)\ge\lceil iy\rceil$. At the meeting the two first graded polynomials are both nilpotent and the other has invertible constant term. In weights $-iy$ they give the same rectangle and volumes. The sufficient strict inequalities are
$$
 \begin{array}{ll}
 (\ell-1/2)y>\lfloor\ell b\rfloor & (1\le\ell\le n),\\
 (\ell-1)y>\lfloor\ell b\rfloor & (2\le\ell\le n),\\
 \lceil iy\rceil-ib>b & (1\le i\le m).
 \end{array}
 \tag{5}
$$
The first compares the graph character and the entire weak first reading. Indeed upper elimination gives the common Whittaker character. An entry of the lower factor at distance $h\ge0$ has valuation $\ge(h+1/2)y$, hence is strict on return to $b$. Its trace against the last-column difference vanishes by the first inequality. The reverse translation quotient is $1+\sum a_\ell D^{-\ell}$, strict by that same inequality. Its inverse action cancels the $\ell=1$ monic phase. The second inequality kills the rest. The forward quotient by $e_0$ is $1+\sum_{i\ge1}(e_i/e_0)A^i$. Its shift at $b$ is bounded by the left side of the third inequality. It commutes with the companion and remains a norm unit through the cuts, since at the terminal cut it has constant term one in the nilpotent quotient. Thus (7.4) recovers its initial action. If the last bound weakens to $>b/2$ the action is still the strict trace. Under the first inequality, the surviving forward and reverse phases in the ratio are accordingly
$$
       \psi\!\left(-\sum_{i\ge1}(e_i/e_0)\operatorname{tr} A^{i+1}
                     +\sum_{\ell\ge2}a_\ell\operatorname{tr} D^{1-\ell}\right).
 \tag{6}
$$
The signs in the exceptional terms below are residue signs. The graph comparison is pointwise, so it requires no assumption on the sign of the common reverse integral.

For rank eight substitute into (5). All three inequalities hold at $(b,y)=(1/8,1/4),(1/4,1/2),(3/8,2/3)$ and hence above the indicated $y$. There are precisely two remaining deeper cases.

* At $(1/4,1/3)$, $m=3$, only $\ell=4$ and $i=3$ can survive. The leading shift on the torsion-one type is the two-step shift on eight binary layers. Its graded polynomial is $(Z^4+1)^2$, so $\overline{t a_4}=0$. Also $t\operatorname{tr} A^4$ vanishes on reduction by the same leading shift. Thus (6) is one.
* At $(3/8,1/2)$ only $\ell=3$ and $i=2$ can survive, with forward shift $\ge1/4>3/16$. The reverse term vanishes since $\operatorname{tr}D^{-2}=(e_1/e_0)^2-2e_2/e_0$ has valuation at least two. The forward sign is $(-1)^{a\overline{e_2/(te_0)}}$, using $\overline{t\operatorname{tr} A^3}=a$ from §4 below. The digit $\overline{e_2/(te_0)}$ is one in rank two. In rank four the graded polynomial setting the graded $t$ to one is $(Z^2+1)^2$ for $P_4,B_*$ and $(Z^2+c)(Z^2+c^2)$ for $B_i$, $c^2+c=1$. The latter and only the latter has nonzero middle coefficient. This gives (4) squared precisely where required.

For the promised smaller check take $n=4,b=1/2,m=1,y=1$ with test $\xi$. Only $\ell=2$, $i=1$ can survive and the first bound remains strict. The forward trace $t\operatorname{tr} A^2$ has zero residue by Newton's identity. The reverse trace reads $\overline{t a_2}$, the middle coefficient just computed. Since $W(\xi)=1$ this gives exactly the claimed digit of $\det N$.

## 4. The three split constructions

**Swan one.** Use the ordinary affine type of [Epi §§2.1–2.2](https://arxiv.org/pdf/1302.4304#page=6). For example $A^8=A+t^{-1}$ gives a separable coefficient of trace zero. The principal multiplier $1+tA$ is invisible on the type. Thus with trivial center the inverse field value at $A$ can be any eighth root of unity, and it is the standard phase. This realizes all the arithmetic choices. Every positive test is covered by §3.

**Swan two.** For existence on the complete period-eight chain, write $\Delta e_i=e_{i+1}$, $e_{i+8}=te_i$. Use
$$
 \gamma=\Delta^{-2},\qquad
 A=\gamma+\Delta^{-1}\operatorname{diag}(1,1,0,0,0,0,0,0).
$$
The symbol of $h=t A^4-1$ is $\Delta$ at grade one. The four single-perturbation terms run through each parity cycle once. Thus $1,h,\ldots,h^7$ have distinct shifts modulo integers, each with invertible symbol. They span the algebra of $A$ by the degree bound eight, and every nonzero combination is invertible by its unique leading shift. The field is totally ramified. An order element commuting with $A$ modulo the order commutes with $h$ modulo grade two, hence is scalar modulo the radical. The even projection attains critical index $-1$. This gives a simple stratum with the minimal quartic approximation $\gamma$ at $1/8$. Its distance from the affine quartic is exactly $1/8$, since no truncation strictly below it admits degree four. By R (5.1) the pair Swan against $D_4$ is $32(3/16+1/32)=7$.

We recall the finite calculation of [Eight-matrix §§1–4](../Eight-matrix.md). The extended group is $\langle\Delta\rangle U^1$, since the field prime differs from $\Delta$ by an element of $U^1$ and the weak group is $U^1$. The trace character on $U^2$ uses $\gamma$. For a binary one-step increment with digits $x_i$ denote its operator by $A(x)$. Then
$$
        A(x)A(y)=(-1)^{\sum x_{i+1}y_i} A(x+y).
$$
The even and odd products of the individual generators are equal central signs under rotation. They must both be negative. Otherwise there is a common fixed vector for all even generators, since odd operators flip adjacent pairs of even eigenvalues. On the shears from the even span to the odd span its compactly induced coefficient is one on the intersection with $U^1$ and zero outside. Indeed these shears have no grade-two term and any shear in the extended group has zero valuation shift. The positive integral contradicts cuspidality.

On the odd-weight strings $v\in\mathbf F_2^4$ take the even generators to be signs $(-1)^{v_i}$ and the odd generators translations by $f_i+f_{i+1}$ with sign $(-1)^{[i=0]}$. Here $f_i$ are the coordinate vectors and $S f_i=f_{i+1}$. This realizes the irreducible representation by transitivity on the eight even eigenspaces. Choose the real orthogonal rotation $T$ sending $|f_0\rangle$ to the positive normalized constant vector and sending even generators to odd generators and odd generators to the next even ones. The translation rule determines all columns since the full products agree. Its row at $f_1$ is constant positive, hence $T^2|f_0\rangle=|f_1\rangle$. With $B|v\rangle=(-1)^{v_0}|Sv\rangle$ this gives $T^2=-B$ by irreducibility and $T^8=-I$. On the Fourier support $\Delta^{-2}U^1$ of the inverse trace character of $U^2$, the normalized remaining sum is
$$
       2^{-4}\sum_{x\in\mathbf F_2^8} A(x)^{-1} T^2
              = B^{-1}T^2=-I .
$$
Indeed summing over even digits forces $x_{2i+1}=v_{i+1}$ on a basis vector before the rotation. This gives a self-dual raw type with center $\nu_{-1}$ and standard root $-1$. Its pair root against $D_4$ is a sign by duality. Choose between $T$ and $-T$ so this sign is positive, possible because the pair Swan seven is odd. Twisting by $z^8=-1$ gives the stated center, standard and detecting roots. No assumed value of that initial detecting integral is needed.

**Swan three.** As in [S3-shallow §§2–3](../S3-shallow.md) use
$$
 \varpi^8=t(1+a\varpi+\varpi^7),\quad A=\varpi^{-3},\quad
 u=\Lambda(1+\varpi),\quad x=\Lambda(\varpi).
$$
This is minimal of index three. The character on $U^2$ is the trace character at $A$. Newton sums give $\operatorname{tr}\varpi^{-i}=(-a)^i$ for $1\le i\le6$. Hence $u^2=(-1)^a$ by evaluating the square, $x^8=u^a$ by the center and $W=(-1)^a x^3$ by Godement–Jacquet. The terms involving $2$ on squaring have zero residue trace. Also $\overline{t\operatorname{tr}A^3}=a$ from $tA^3=\varpi^{-1}(1+a\varpi+\varpi^7)^{-1}$. Thus the set of standard phases for a fixed $u$ is exactly the arithmetic one.

For $r=3,4$ take the dualized $D_r$ at a companion $D$ with $D^r=D+t^{-1}$ and field value one. At the scalar cut $3/8$ all terminal weights differ by multiples of $1/8$, so there is no weak grade $3/16$. The two strict characters cancel the graph term of R (7.13) by trace cyclicity. The monic phases and translations give
$$
 \frac{W(\Pi_X\times D_r)}{W^r}
  =\Lambda(1-A^{1-r}-t^{-1}A^{-r})^{-1}\Lambda_D(P_A(D)).
$$
Both readings are one for $r=4$ by shift. For $r=3$ the first field argument has the same character as $1-\varpi^9/t$. Dividing by $1+\varpi$ gives $1-a\varpi^2+a\varpi^3$ modulo $\varpi^4$, with character $(-1)^a$, so the inverse reading is $u$. Write $P_A=\sum d_i Z^i$. Among $d_i/d_0$ only $i=2,5,8$ can reach the first test grade. They are respectively $0,-3t^2a-3t^3a^2,-t^3$ by taking the norm of $-t-t(a+Y^2)X+Y^2X^2$ modulo $X^3-Y$ and reversing the polynomial. Both $t^2\operatorname{tr}D^6$ and $t^3\operatorname{tr}D^9$ reduce to one. Thus the second reading is $(-1)^{1+a}$, giving exactly $g=-u^{-1}$. The cubic choice and the standard phase therefore give a single split lift for every arithmetic entry.

## Scope

The proof replaces the named low-Swan arithmetic constructions by an equivalent selection from the Fourier data and the displayed tests. It needs the identities of Scalar, the local results in Smaller and the indicated split integral and simple-type results. It has no need for a rank-eight correspondence, an identification of the named cubic inducing fields or the original arithmetic half-integral endpoint lemma. It does not independently certify every entry of a historical CSV. The higher-level comparisons, torsion greater than one and the other Swan layers are treated separately.
