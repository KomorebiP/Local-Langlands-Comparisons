# Split phases below level three quarters at Swan six

Research calculation for review · 30 December 2026

Let $F$ have two residue elements in either characteristic, $t$ a uniformizer and $\psi$ of conductor ideal $\mathfrak p$. Let $\Pi$ be any rank-eight supercuspidal of Swan six, $W=W(\Pi)$ its central epsilon value, and $I=W^4$ after centering the large row on $t$. I use [S6-models](S6-models.md), [S6-one-standard](S6-one-standard.md) and [S6-standard](S6-standard.md). For a supercuspidal test $L$ of rank $m\le4$, Swan $w$ and level $w/m<3/4$ define
$$
 Q_L=\frac{W(\Pi\times L)}{W^m\omega_L(t^6)} .
$$
These quotients are invariant under unramified translation of either representation. The pair Swan is $6m$, ordinary conductor $14m$ and Euler factors are one. Thus the formulas determine the full factors at these levels.

## 1. Results

Use the test conventions of [S5-matrix §1](S5-matrix.md) and [S5-deep §1](S5-deep.md). In particular $D$ is the rank-two Swan-one test and $B_*,B_j,P$ are the Swan-two quartics, $j=0,1,2$. Write $L(v)$ for the two cubic tests of Swan two with $v=\pm i$ the scalar on $1+w_0$ for the test parameter $w_0^{-2}$ with $w_0^3=t$. I use the test itself to specify $v$, even though the integral puts the dual in the second slot.

| Test | $Q_L$ |
|---|---|
| Tame, or rank three or four of Swan one | $1$ |
| $D$, or any $B_j$ | $(-1)^\alpha$ |
| $B_*$ or $P$ | $1$ |
| $L(v)$ | $q_v$ below |

**Torsion one.** Use the bits $a,b,c$ of [S6-models §1](S6-models.md), setting unused bits to zero.

| Critical index $r$ | $\alpha$ | $q_v$ |
|---:|---:|---|
| 1 | $0$ | $-1$ |
| 3 | $0$ | $(-1)^{1+b}$ |
| 5 | $1+b$ | $I^2 v^{b-1}(-1)^{1+(1-b)c}$ |

All bit expressions in exponents of $-1$ are binary. At index five $I^4=(-1)^b$. The two cubic tests recover $b$ there and distinguish the $c$ choices when $b=0$. At $b=1$ these tests leave the $c$ bit unresolved. At index three they distinguish the $b$ bit regardless of the quartic group. They do not distinguish the two extensions for fixed $a,b$.

**Torsion two.** Over the unramified quadratic $E$ with residue field $k=\mathbf F_4$, use the quartic of S6-standard,
$$
 u^4=t(1+[a]u+u^3),\qquad B=[c]u^{-3},\quad a\in k,\quad c\in k^\times.
$$
Use its interior simple character $\theta$ and write $\ell(x)=\theta(1+[x]u)$ for $x\in k$. In the repeated case use $c=1,a\in\mathbf F_2$ with the lifted character, so $\ell(1)$ is the square of the binary quartic value. Write $\operatorname{Tr}:k\to\mathbf F_2$ for the residue trace. Then
$$
 \boxed{\begin{aligned}
 \alpha&=\operatorname{Tr}(a/c),\\
 g&=\operatorname{Tr}((a+1)/c),\\
 h&=1+\alpha+[a\ne0]+\operatorname{Tr}(a),\\
 q_v&=(-1)^h\,v^{-g}\,\ell(1)^{-1}.
 \end{aligned}}                                                    \tag{1}
$$
Here $[a\ne0]$ is the indicator and $[x]$ on a residue element is its multiplicative lift. In particular $\ell(1)^2=(-1)^{\operatorname{Tr}(ca)}$. Formula (1) respects simultaneous conjugation of the label and character. I describe its separation power in §5.

## 2. Integral at the scalar meeting

Let $A$ be the actual large parameter and $D'$ the companion in the dualized slot. Write $P_A(Z)=\sum_{j=0}^8 d_jZ^j$ and $P_{D'}$ for the characteristic polynomials including repetitions. I use [R §§7.3–7.5](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=38) and [R 18.18–19](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=125) as in [S3-shallow §3](S3-shallow.md). At the scalar meeting $y=3/4$ the first initial relation has nonzero constant and the second is nilpotent. All powers weights and rectangular shifts are multiples of $1/4$. Thus every weak increment at $y/2=3/8$ is strict. The two strict traces in (7.13) cancel the graph phase pointwise. Normalize the Whittaker evaluations to one and take unitary data. Translations can be evaluated on the initial spaces by (7.4). The volume and modulus factors are positive.

The translation $A$ itself on the first Whittaker row has inverse phase $W/\psi(\operatorname{tr} A)$ by the same formulas against the trivial line as in [S4-interior §1](S4-interior.md). This assertion holds as a left eigenrelation even if the field operator is not scalar on the whole inducing space. Indeed the translated row is proportional to the original by (7.9), (7.12)–(7.13) on all vectors with nonzero evaluation and hence by linearity. Unitarity determines the positive normalization. The monic frame for a test of rank $m$ contributes the $m$-th power of this trace sign, since the test trace is integral and multiplied by eight. Center signs at $-1$ are trivial. The factor $d_0$ in the second translation has valuation $-6$ and the test center is unramified, giving $\omega_L(t^6)$ in the dualized slot.

It follows that the only remaining arguments are
$$
 F_L=P_{D'}(A)A^{-m},\qquad G_L=P_A(D')/d_0,                       \tag{2}
$$
read inversely in the first character and directly in the dualized second. They are principal units by the strict level gap. In a repeated module this means evaluating the polynomial unit at the field parameter. Indeed [R 18.18(ii), Steps 3–4](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=128) says that a polynomial translation differs from simultaneous field multiplication on the initial space by an element of the strict group of character one. In that case the action on a principal unit is the product of the diagonal restrictions. When $B_*$ has standard value one, we can also replace the test by two copies of $D$ as in [S4-types §5](S4-types.md). For any tame test use replacement by $m-1$ trivial lines and the unramified center, giving $Q_L=1$.

The conjugate-root bound gives $v_F(d_j/d_0)\ge\lceil3j/4\rceil$. Write
$$
 e_j=\overline{t^{-\lceil3j/4\rceil}d_j/d_0}.
$$
Equivalently these are the first possible residues of the elementary symmetric sums of $A^{-1}$, up to the invisible residue sign. In particular $e_8=1$ and $e_1=\overline{t^{-1}\operatorname{tr} A^{-1}}$.

**Levels at most one half.** For the Swan-one tests of ranks $m=3,4$ choose $P_{D'}=Z^m-Z-t^{-1}$ as in S3-shallow. The increments in $F_L$ have shift greater than $3/4$ and those in $G_L$ have shift greater than $1/m$. For the remaining tests of level $1/2$ one may use
$$
 Z^2-t^{-1},\quad (Z^2-t^{-1})^2,\quad
 Z^4+t^{-1}Z^2+t^{-2},\quad (Z^2-t^{-1})^2-t^{-1}Z
$$
for $D,B_*,B_j,P$ respectively, as in [S4-types §§5,7](S4-types.md). On the smaller side only $j=1$ in $G_L$ can reach shift $1/2$. Its strict trace vanishes since the leading square has even trace. Indeed $t(D')^2$ has scalar initial action of even multiplicity on the quadratic or quartic field line, over the unramified quadratic first in the $B_j$ case. On the larger side the only terms in $F_L$ that can have shift at most $3/4$ are $\pm t^{-1}A^{-2}$ for $D$ and $B_j$. These have shift $1/2>3/8$. Their strict character is $(-1)^{e_1}$, so $\alpha=e_1$. In the repeated and $P$ polynomials the coefficient $-2t^{-1}$ disappears at this precision even in mixed characteristic.

**Cubic level two thirds.** Take $D'=-w_0^{-2}$ and $P_{D'}(Z)=Z^3+t^{-2}$. Its field principal-unit character is the inverse of the test character by [S4-four §4](S4-four.md). Thus
$$
 F_L=1+t^{-2}A^{-3},\qquad
 G_L\equiv 1+(e_1+e_4)w_0+(e_2+e_5+1)w_0^2\bmod w_0^3.
$$
Indeed the possible orders in $w_0$ are $3\lceil3j/4\rceil-2j$, namely $1,2,3,1,2,3,4,2$ for $1\le j\le8$. The sign at $1+w_0^2$ is $-1$ since $v^2=-1$. Denote the large principal-unit action by $\theta_A$ with the product convention in multiplicity two. I obtain
$$
 q_v=\theta_A(1+t^{-2}A^{-3})^{-1}\,
       v^{-(e_1+e_4\bmod 2)}(-1)^{e_2+e_5+1}.                    \tag{3}
$$
All calculations on the small cubic in this expression are modulo $w_0^3=t$, so no lifted carry is discarded at a nontrivial digit.

## 3. Torsion-one digits

Use the period-eight matrices $A=\beta$ and $\gamma=\gamma_a$ of S6-models with its bits $a,b,c$. I record the whole finite calculation reduced to five signs. Let $\Delta=t^3A^4-1$ and $F_3=1+t^{-2}A^{-3}$. The field element $F_3$ has increment of shift two in this period. For $r=1,3$ put $Y=t^{-2}\gamma^{-3}$ and $H=F_3/(1+Y)-1$, taking the inverse factor on the right. Then
$$
 \theta_A(F_3)=(-1)^a\psi(\operatorname{tr}((A-\gamma)Y+A H)).
$$
Indeed $H$ has shift at least $2+6-r\ge5$. The action on $1+Y$ comes from the two identical copies of the quartic character, times the perturbing trace from the recursion at index $(r+1)/2$. The quartic unit has increment of shift one there, and its character squared is $(-1)^a$ by [S6-top-matrix §2](S6-top-matrix.md).

For $r=5$ take $H=F_3(1+\Delta)^{-2}-1$. Both numerator and denominator have the same shift-two correction, so $H$ has shift at least three. Its degree-three symbol is zero or constant one because this is a field increment on a complete binary chain. Thus [S6-one-standard §§2–3](S6-one-standard.md) gives
$$
 \theta_A(F_3)= I^{-2}\psi(\operatorname{tr}(A H)).
$$
Here the normalized degree-three generators are trivial on the parity-constant symbols. This is the half-index case where using the strict formula without the parity check would be insufficient.

The finite evaluations are as follows. The last column $s$ gives $\theta_A(F_3)=(-1)^s$ in the first two rows, $I^{-2}(-1)^s$ in the third.

| $r$ | $e_1$ | $e_2$ | $e_4$ | $e_5$ | $s$ |
|---:|---:|---:|---:|---:|---:|
| 1 | 0 | $a$ | 0 | 0 | $a$ |
| 3 | 0 | $a+b$ | 0 | 0 | $a$ |
| 5 | $1+b$ | $c$ | 0 | $b$ | $b(1+c)$ |

For a reproducible calculation use the source masks of S6-models. The product of shifts $i,j$ with digits $x,y$ has shift $i+j$ and digits $x_{k+j}y_k$ at source $k$. Inverses are computed by stripping the leading shift and using the geometric sum through degree six. For the $e_j$, in each column of $ZI-A$ choose the diagonal monomial or one indicated shift, retaining distinct targets. Record the number of diagonal choices and the power of $t$ from the wraps. The parity at $j$ diagonal choices and power $-6+\lceil3j/4\rceil$ gives $e_j$, since the leading unit of $t^6 d_0$ is one. For $s$ take the trace by summing the degree-zero digits. These computations are integral before reduction. The symmetrically weighted terms in each determinant coefficient all have valuation at least its ceiling bound, while the unit computations need only relative shifts through six, below the shift of two in mixed characteristic. [The finite check](S6pm_digits.py) verifies all ten models. Substituting in (3) gives §1.

## 4. Torsion-two digits and independence of the representative

Here $A$ has an $E$-linear realization, viewed on an eight-dimensional space over $F$. In full degree identify the interior character by [S6-standard §2](S6-standard.md). In particular after conjugation $A-B$ has shift at least $-1$ in period four, by equality of the strict restriction on $U^2$ over $E$. When the class is repeated, take the two binary copies directly, identified with the $E$-linear realization by a constant basis. In that case there is no change to the parameter.

The representative $B$ need not generate the full octic field. I show that replacing $A$ by $B$ in the **combined** expression (3) is valid. Put $Z=A-B$ and use period-four shifts. We have
$$
 A^{-1}-B^{-1}\equiv-B^{-1}ZB^{-1}\pmod{\mathfrak P^7}.
$$
In a difference of elementary sums of order $j$ the shift bound is $3j+2$ by multilinearity, using the matrix entries on the two-dimensional grades. Along each principal minor the chain offsets telescope. Thus $e_1,e_4,e_5,e_8$ are unchanged. For the second sum the only correction is
$$
 e_2(A)-e_2(B)=\overline{\operatorname{tr}(t^{-2}B^{-3}Z)}.           \tag{4}
$$
In fact the first variation at $U=B^{-1}$ in direction $V=A^{-1}-B^{-1}$ is $\operatorname{tr} U\operatorname{tr} V-\operatorname{tr}(UV)$. The two traces in the product have valuation at least one and two, respectively. The quadratic variation has shift at least ten, so also disappears after division by $t^2$.

The unit $F_3(B)=1+t^{-2}B^{-3}$ acts by $\theta(F_3(B))$ since it belongs to the interior simple-character group. The quotient $F_3(A)F_3(B)^{-1}$ has increment of shift at least three. Its strict character has sign exponent equal to (4). Indeed pair each of the three linear variations of $B^{-3}$ with $B$, using cyclicity. Their sum is $-3\operatorname{tr}(t^{-2}B^{-3}Z)$. The omitted terms all have positive shift after pairing, including the use of $A$ instead of $B$ and the denominator correction. Since $-3$ reduces to one, the sign cancels exactly the $e_2$ correction in (3). This proves the replacement without requiring a field action of $B$ on the whole inducing representation.

Now $F_3(B)=1+u(1+[a]u+u^3)^2\equiv 1+u+[a]^2u^3\bmod u^4$, since $[c]^3=1$. The third unit digit has trivial character by the even leading trace in the quartic, so $\theta(F_3(B))=\ell(1)$. The second digit has value $\theta(1+[x]u^2)=(-1)^{\operatorname{Tr}(cax)}$ since the reciprocal polynomial gives trace of $u^{-1}$ reducing to $a$. This gives the claimed square of $\ell(1)$.

For the determinant first take the four elementary sums $p_j$ of $B^{-1}$ over $E$. Their leading residues are
$$
 \overline{p_1/t}=a/c,\qquad \overline{p_2/t^2}=a^2/c^2,\qquad
 \overline{p_4/t^3}=1/c.
$$
Indeed the first two elementary sums of $u^3$ are $t^3+3[a]t$ and $3[a]^2t^2-3t^3$ by integral Newton identities. The norm of $u$ is $-t$. Multiply the determinant polynomial by its coefficient conjugate and use $v_E(p_3)\ge3$. This gives
$$
 e_1=\operatorname{Tr}(a/c),\quad
 e_2=\operatorname{Tr}(a/c)+[a\ne0],\quad
 e_4=\operatorname{Tr}(1/c),\quad e_5=\operatorname{Tr}(a).
$$
These formulas in (3) prove (1), including the repeated cases.

## 5. What the cubic digit distinguishes

Retain the simultaneous signs with [S6p-upper-matrix (1)–(3)](S6p-upper-matrix.md). Write $Q$ without a subscript for its upper-test unit value and $\rho$ for the action of $[c]^{-4}$ there. For full-degree torsion two,
$$
 \ell(x+y)=\ell(x)\ell(y)(-1)^{\operatorname{Tr}(caxy)},\qquad
 Q=\ell(c)(-1)^{\operatorname{Tr}(ca)},\qquad I/\rho=\ell(a)^{-1}.
$$
Indeed the product of two first-digit units compared with their sum leaves second digit $xy$ and an invisible third digit. The unit $1+tB$ has first two digits $c,ca$, giving the sign $(-1)^{\operatorname{Tr}(ca)}$ relative to $\ell(c)$. In the square of $\ell(c)$ the second digit is instead $c^2$, giving $(-1)^{\operatorname{Tr}(a)}$. Finally the standard unit $1+[a]u+u^3$ has character $\ell(a)$, of order dividing four. The formulas for $Q,I$ use the common convenient model of the two calculations after their respective representative corrections.

For $c=1$ the cubic quotient is $-1$ for the four repeated classes and $+1$ for the six full-degree classes with binary $a$. Indeed for the latter the two exchanged characters have $\ell(1)=-(-1)^a$, by [S6p-upper-matrix §3.2](S6p-upper-matrix.md). When $c=1$ and $a$ is nonbinary, $\alpha=1$ and $q_v=v^{-1}Q$ with $Q=\pm i$. The two choices at fixed $I$ are distinguished by this cubic value. The three residual extensions in full degree at $c=1$ are invisible in these unequal-level formulas and $I$.

For $c\ne1$ fix one primitive cube root for $c$ by Frobenius. Write $J=I/\rho$. Then

| $a$ | $\alpha$ | $J$ | $q_v$ |
|---|---:|---|---|
| $0$ | 0 | $1$ | $-v^{-1}\ell(1)^{-1}$ |
| $1$ | 1 | $\pm i$ | $-J$ |
| $c$ | 0 | $\pm i$ | $-v^{-1}\ell(1)^{-1}$ |
| $c^2$ | 1 | $\pm i$ | $-JQ$ |

For the last row $\ell(c^2)=-\ell(1)\ell(c)$ by the multiplication law. The value $\rho$ is the cube-root factor of $I$. Thus $\alpha$ and $J$ leave a possible ambiguity only between $a=1,c^2$, distinguished by the imaginary and real cubic answers respectively. Once $a$ is known the cubic gives $\ell(1)$, while $Q$ is recovered from the upper formula using a single level-one character test. These values determine $\ell$ on the binary basis $1,c$ of $k$ and therefore the whole quartic unit character. The residue datum is determined by $\rho$. In this manner **all 48 nonbinary-leading classes are separated** by the conductor pattern, standard invariant and unequal-level tests on the matrix side.

[S6pm_probes.py](S6pm_probes.py) checks this table, both cubic choices and Frobenius invariance for the 48 quartic characters before adjoining the residue datum. It gives 16 distinct vectors $(\alpha,J,q_i,\mathcal R_\Pi(\text{level-one line}))$ for each $c\ne1$.

For torsion one the upper test of rank and level one gives $I^2(-1)^{b(1+c)}$ at critical index five. It reads the $c$ bit when $b=1$, complementary to the cubic in §1. Thus all 16 such classes are separated at this stage, since the four extensions for fixed bits give distinct $I$. At index three the same upper test gives $(-1)^{a+b}$, compatible with $q_v=(-1)^{1+b}$ but still insensitive to the extension choice. At index one the nearest quartic already distinguishes the classes. This is a split-side calculation only. The conductor pattern means the ordered quartic conductor vector. Equal-level phases remain separate.
