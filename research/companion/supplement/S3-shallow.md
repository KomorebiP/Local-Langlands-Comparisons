# Rank eight at Swan three, the four matrix orbits and their smaller tests

Research argument for review · 30 December 2026

Let $F$ have two residue elements, $t$ be a uniformizer and $\psi$ have conductor ideal $\mathfrak p$. Put $W$ for the central epsilon value at $1/2$. All small entries here are supercuspidal. I use local simple types and the split integral calculations of [Ueda, R §§7 and 18.7](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=40), without a rank-eight correspondence.

## 1. The matrix answer

Write $D_r$ for the rank-$r$ Swan-one row of trivial center and root one from [Wild-route §2](Wild-route.md), $r=2,3,4$. They are self-dual. Indeed the dual has the same center and Swan, and its root is one by the functional equation since the center is trivial. These data select a unique row in the binary affine models.

Every rank-eight supercuspidal of Swan three has unramified center. After normalizing the center at $t$, the four inertial classes have labels $u\in\{1,-1,i,-i\}$. Write $a=0$ if $u^2=1$, $a=1$ if $u^2=-1$. The eight lifts per class are parametrized by $z^8=u^a$. My formulas for their representatives $\pi$ are
$$
 W=W(\pi)=(-1)^a z^3,\qquad W^8=u^{3a},\qquad
 \frac{W(\pi\times D_3)}{W^3}=(-1)^{1+a}u=-u^{-1},\qquad
 \frac{W(\pi\times D_4)}{W^4}=1 .
$$
The two pair conductors are $33$ and $44$. The **cubic** test distinguishes all four inertial classes. The standard value then selects each lift. Thus these are arithmetic requirements on a putative match, not a proof of the arithmetic identities.

Here is the rest of the matrix table for a test $L$ of rank $r\le4$, Swan $w$ and center $\omega_L$. Write $s_0$ for the pair Swan so the conductor is $8r+s_0$ and the epsilon factor is its central value times $2^{-s_0(s-1/2)}$.

| Test | $s_0$ | $W(\pi\times L)$ |
|---|---:|---|
| Tame | $3r$ | $W^r\omega_L(t^3)$ |
| $D_3$ or $D_4$ | $3r$ | As above |
| Rank two, $w=1$ | 8 | $(-1)^a W(L)^8$ |
| Rank four, $w=2$, nonscalar torsion two ($B_j$ in [Fifty-seven](Fifty-seven.md)) | 16 | $(-1)^a W(L)^8$ |
| Rank four, $w=2$, other cases | 16 | $W(L)^8$ |
| Any positive test level $w/r\ge 2/3$ | $8w$ | $W(L)^8$ |

Include unramified shifts in the second row by multiplying the answer by the shifting scalar to the power $3r$. All Euler factors are one. For the conductor formulas the input levels are unequal, so [Bushnell–Henniart (5.4.1)–(5.4.2)](https://arxiv.org/pdf/1510.01528v2#page=24) gives the larger level as normalized pair Swan. A tame test is replaced by $r-1$ trivial lines and its unramified center by [R 18.18–19](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=125), as in [Binary-two §2](Binary-two.md).

## 2. Construction and standard factor

For $a=0,1$ choose
$$
 \varpi^8=t(1+a\varpi+\varpi^7),\qquad K=F(\varpi),\qquad B=\varpi^{-3}.
$$
The term $\varpi^7$ is a convenient separability adjustment. The equation is Eisenstein with nonzero derivative, and $F[B]=K$ by its valuation. Use the ideal chain of $K$ in the split algebra, with radical $\mathfrak P$, $U^j=1+\mathfrak P^j$. Its period is eight. This is a minimal stratum of index three since $3$ and $8$ are coprime and the residue extension is trivial.

In the minimal odd-index case of [Bushnell §§4, 9](https://maths.dur.ac.uk/events/Meetings/LMS/2011/GRAF11/papers/bushnell.pdf#page=10) and [R 16.1](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=87), $H^1=J^1=U_K^1 U^2$. The extended inducing character $\Lambda$ on $K^\times U^2$ restricts on $U^2$ to
$$
 \theta(1+X)=\psi(\operatorname{tr}(BX)).
$$
In detail the half-index cut for both groups is two. The element $B$ commutes with $K^\times$, which normalizes the chain, so $\theta$ is invariant and a character on $K^\times$ agreeing on $U_K^2$ defines the extension. The finite cuspidal datum has rank one over the two-element field. The minimal maximal simple type construction gives a supercuspidal by compact induction, with standard Swan three. Conversely the denominator eight of the level forces a totally ramified degree-eight field and a minimal stratum for every such row. Its center is trivial on $1+\mathfrak p$ since these scalars lie in $U^8$.

The polynomial of $\varpi^{-1}$ is $X^8+aX^7+X-t^{-1}$, so
$$
 \operatorname{tr}(\varpi^{-j})=(-a)^j\qquad (1\le j\le 6)
$$
by Newton sums. Also $\operatorname{tr}(\varpi^j)=t^j$ for $1\le j\le6$, from the direct polynomial. Put $u=\Lambda(1+\varpi)$. Then
$$
 u^2=\psi\big(\operatorname{tr}(2\varpi^{-2}+\varpi^{-1})\big)=(-1)^a.
$$
These two square roots are exactly the two possible extensions on units since $U_K^1/U_K^2$ has order two. Writing $z=\Lambda(\varpi)$, the normalized condition $\Lambda(t)=1$ becomes $z^8=u^a$, since the seventh digit contributes trivially. All choices thus exist.

As in [Standard §2.1](Standard.md), the Godement–Jacquet test on $U^2$ with weight $\theta^{-1}$ has Fourier support $B+\mathfrak P^{-1}=B U^2$ by the trace duality of the chain. On that support the additive phase cancels the inverse scalar character except for $\psi(\operatorname{tr}B)$. The central value is therefore
$$
 W(\pi)=\psi(\operatorname{tr}B)\Lambda(B^{-1})=(-1)^a z^3 .
$$
An unramified twist by $\nu_x(t)=x$ changes $z$ to $xz$ since $\det\varpi$ has valuation one. For fixed $u$ the eight standard roots are distinct. The distinction of the four inertial orbits follows from §3. This exhausts the possibilities by [Geometry-route (1)–(2)](Geometry-route.md), giving four inertial classes, each with one unramified self-twist. No exhaustion by a rank-eight correspondence is invoked.

## 3. The two shallower wild tests

Apply [R (7.9), (7.12)–(7.13), pp. 40–42](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=40) with $B$ in the first slot and the parameter $A$ of $D_r^\vee$ in the second, for $r=3,4$. The second slot is dualized in those formulas. We may use
$$
 P_A(Z)=Z^r-Z-t^{-1},\qquad
 P_B(Z)=\sum_{j=0}^8 d_j Z^j,\qquad d_8=1.
$$
Indeed $A^{-1}$ has an Eisenstein polynomial. This is an index-one minimal affine row, with trace of $A$ zero. The character $\Lambda_A$ on its field and pro-unipotent group has trivial center and can be taken with standard root one. In particular $A^r=t^{-1}(1+tA)$, and $1+tA$ has shift $(r-1)/r>1/r$, hence acts trivially. This realizes exactly the required row by the binary Swan-one classification.

At the meeting $y=3/8$ the two graded relations are coprime, as $A$ has smaller level. All powers weights are $-iy$ in either block. Shifts on all rectangles lie in $\frac18\mathbf Z$, so the strict and weak groups at $y/2=3/16$ coincide. In (7.13) the two Levi characters therefore contribute
$$
 \psi\big(\operatorname{tr}((L'B-AL')v)\big).
$$
Indeed on increments of shift $>y/2$ the characters are the linear trace characters of the displayed companions, and quadratic terms vanish. This cancels the additive factor in the formula everywhere on the rectangle. Only the translations $T=P_A(B)$ and $S=P_B(A)$ remain. Their scalar actions can be read on the initial inducing spaces by [R (7.3)–(7.4), pp. 38–39](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=38). In particular on the shallower path $S/d_0$ remains a norm unit through the meeting. Each coefficient $d_j/d_0$ has valuation at least $\lceil 3j/8\rceil$, so its initial polynomial at the meeting is a unit in the nilpotent graded quotient. It commutes with $A$ and preserves all strict projectors. There is no propagation needed for $B$ beyond its initial scalar cut.

Choose unitary data and normalize both Whittaker values to one. All determinant and volume terms are positive, both translation actions are nonzero, and unitarity identifies the central value with the phase of the quotient. The monic frame contributes $\psi(r\operatorname{tr}B)$ since $\operatorname{tr}A=0$, and the central sign in (7.9) is one. It follows that
$$
 W(\pi\times D_r)
 =\psi(r\operatorname{tr}B)\,\Lambda(T)^{-1}\Lambda_A(S).
 \tag{1}
$$

**Evaluation on the smaller space.** The polynomial with roots the conjugates of $\varpi^3$ is
$$
 Y^8-3t^2Y^3(a+Y^2)-t^3-t^3 Y(a+Y^2)^3 .
$$
Indeed reduce $X^8-t(1+aX+X^7)$ modulo $X^3-Y$ and take the norm of $-t-t(a+Y^2)X+Y^2 X^2$. For $p+qX+sX^2$ this norm is $p^3+q^3Y+s^3 Y^2-3pqsY$. The desired companion polynomial divided by $d_0$ is the reverse polynomial. Thus
$$
 d_2/d_0=0,\quad d_5/d_0=-3t^2a-3t^3a^2,\quad d_8/d_0=-t^3 .
$$
For $r=4$ one has $\lceil 3j/8\rceil-j/r>1/r$ for all $1\le j\le8$, so $S/d_0$ acts trivially. For $r=3$ equality occurs at exactly $j=2,5,8$, with strict inequality elsewhere. The $j=2$ term vanishes. Thus
$$
 \Lambda_A(S)=\psi\left((d_5/d_0)\operatorname{tr}(A^6)
                        +(d_8/d_0)\operatorname{tr}(A^9)\right)
             =(-1)^{a+1}\qquad (r=3).
$$
Here the center is trivial and the index-one character reads the trace. The two leading residues of $t^2\operatorname{tr}(A^6)$ and $t^3\operatorname{tr}(A^9)$ are one since $t A^3=1+tA$ and $\operatorname{tr}(1)=3$.

**Evaluation on the larger space.** We have
$$
 T/B^r=1-B^{1-r}-t^{-1}B^{-r}.
$$
The middle term has shift at least $6/8$, so omitting it costs no character. For $r=4$ the last term has shift $4/8$ and also disappears. For $r=3$ the remaining factor is $1-\varpi^9/t=1-\varpi-a\varpi^2-\varpi^8$. Modulo $\varpi^4$ the quotient by $1+\varpi$ is
$$
 1-a\varpi^2+a\varpi^3
$$
because $v_K(2)\ge8$ in mixed characteristic. Its character is $\psi(\operatorname{tr}(-a\varpi^{-1}+a))=(-1)^a$. Hence $\Lambda(1-\varpi^9/t)=(-1)^a u=u^{-1}$. Substitution in (1) yields exactly the two ratios of §1. The ratios are unramified invariants since the exponents are $3r$ on both sides.

## 4. Deeper tests

I give the additional changes to [Separated §§2–4](Separated.md) for this row. That argument compares $B$ with the nilpotent companion of a depth-zero row of the same rank and center. Keep its dualized convention, taking $D$ the companion of $L^\vee$ with polynomial $\sum_{i=0}^r e_i Z^i$, including multiplicity. Here the shallow level is $b=3/8$ and the meeting is at the test level $y$. In the first polynomial write $b_j=d_{8-j}$ for $1\le j\le8$.

For $y\ge2/3$ the following strict bounds suffice:
$$
 \begin{aligned}
 (j-1/2)y&>\lfloor 3j/8\rfloor\quad (1\le j\le8),\\
 (j-1)y&>\lfloor 3j/8\rfloor\quad (2\le j\le8),\\
 \lceil iy\rceil-3i/8&>3/8\quad (1\le i\le4).
 \end{aligned}
$$
Each holds by substitution at $2/3$ and monotonicity. These give, in order, equality of weak row values and graph characters, cancellation of the reverse translation with the monic frame, and equality of the forward translations. Consequently the answer is $W(L)^8$ by the scalar-class replacement of the reference row.

At $y=1/2$ the first inequality still holds. In the second the only exception is equality at $j=3$. In the third the only exception is $i=2$, with lower bound $1/4>b/2$. Thus the character used in forward translation is still the strict-cut character on the initial space. By the two translations of [Separated §4](Separated.md) the only corrections to the depth-zero answer are
$$
 \psi\left(-(e_2/e_0)\operatorname{tr}(B^3)\right),
 \qquad
 \psi\left(b_3\operatorname{tr}(D^{-2})\right).
$$
The reverse sign is trivial. Indeed $v_F(b_3)\ge-1$ and $t^{-1}\operatorname{tr}(D^{-2})$ has zero residue. On grades, $tD^2$ acts with each eigenvalue repeated twice, since its underlying relation is a polynomial in the square of the variable in characteristic two. Equivalently the Newton sum $\operatorname{tr}(D^{-2})=(e_1/e_0)^2-2e_2/e_0$ belongs to $\mathfrak p^2$, by $v_F(e_i/e_0)\ge\lceil i/2\rceil$.

For the forward sign note that
$$
 tB^3=\varpi^{-1}(1+a\varpi+\varpi^7)^{-1},
 \qquad \overline{t\operatorname{tr}(B^3)}=a .
$$
The trace of the constant term in this expansion is zero mod $\mathfrak p$, and positive powers have trace in $\mathfrak p$ by total ramification. The residue of $e_2/(te_0)$ is one in rank two because $e_2=1$ and $v_F(e_0)=-1$. In rank four it is one just for the three $B_j$ since the initial relations after setting the graded $t$ to one are $(Z^2+1)^2$ or $(Z^2+c)(Z^2+c^2)$ for $c\in\mathbf F_4^\times$ of order three, as in [Four-revisited §2](Four-revisited.md). This proves the remaining signs in §1.

### Invariant checks

Writing $g=W(\pi\times D_3)/W^3$ gives
$$
 g^4=1,\quad g^2=(-1)^a,\qquad
 W^8=\begin{cases}1&g=\pm1,\\ -g&g=\pm i.\end{cases}
$$
The rank-two Swan-one test and the three nonscalar rank-four Swan-two tests have correction $g^2$. All signs are independent of unramified normalization. These equations are a necessary test on the arithmetic side, and suffice for the shallow binary assignment together with the listed pair values, orbit counts, centers and standard root normalization. No claim about the arithmetic calculation is used in this derivation.
