# Six split types in rank eight at Swan four and torsion one

Research argument for review · 30 December 2026

I take $k_F=\mathbf F_2$, a uniformizer $t$ and $\psi$ of conductor ideal $\mathfrak p$. I use [the split count](Geometry-route.md), [the type recursion in R, §16.1](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=87) and the local split calculations specified below. Here $W$ is the central epsilon value at $1/2$.

## 1. The table

I obtain exactly **four, one and one** inertial classes in three distinct conductor patterns. All have unramified center. Write $D=D_2$ for the rank-two Swan-one row of center and standard value one. In rank four use $P$ for the torsion-one Swan-two orbit, $B_*$ for the doubled $D$ class and $B_j$ for the other three torsion-two orbits, with $\xi_j(c)=\zeta^j$ as in [Binary-two §1](Binary-two.md). Denote the standard value of the large row by $W$ and its center at $t$ by $d$.

| Model | Number | $W^2/d$ | Pair Swan with $D$ | $P$ | $B_*$ | $B_j$ |
|---|---:|---:|---:|---:|---:|---:|
| $A_u$, $u\in\{1,-1,i,-i\}$ | 4 | $u^{-1}$ | 7 | 14 | 14 | 16 |
| $B$ | 1 | 1 | 5 | 12 | 10 | 16 |
| $C$ | 1 | 1 | 6 | 11 | 12 | 16 |

For any other supercuspidal test $L$ of rank $r\le4$ and Swan $w$, the pair Swan is $\max(4r,8w)$. Add $8r$ for the ordinary conductor. All Euler factors are one. In each row the odd exponent in the table determines the unramified orientation among the eight lifts with prescribed center, once the required value is known to occur.

Here are phase formulas using $d=1$ and unitary tests. Write $V=W(\pi\times D)$. In the $B_*$ row take standard value one, in $B_j$ normalize the test center to one.

| Test | $W(\pi\times L)$ |
|---|---|
| Tame | $W^r\omega_L(t^4)$ |
| Swan one, $r=3,4$, center and root one | $W^r$ |
| $w/r\ge 2/3$ | $W(L)^8$ |
| $B_*$ | $V^2$ |
| $B_j$ | $\zeta^j$ times $-u$ on $A_u$, times $1$ on $B,C$ |

Unramified shifts of either argument multiply the answer by the shifting scalar raised to the pair Swan. Sections 6–7 complete the equal-level formulas on the following raw lifts, with $P_0$ self-dual of center $\eta$ and oriented as in [Four-revisited](Four-revisited.md). The $B_j$ column here includes the factor $d^2$ from removing the centering twist.

| Model | $d$ | $W(\pi\times D)$ | $W(\pi\times B_*)$ | $W(\pi\times B_j)$ | $W(\pi\times P_0)$ |
|---|---:|---:|---:|---:|---:|
| $A_u$ | $u$ | $u$ | $u^2$ | $-u^{-1}\zeta^j$ | 1 |
| $B$ | 1 | 1 | 1 | $\zeta^j$ | 1 |
| $C$ | 1 | 1 | 1 | $\zeta^j$ | 1 |

On the arithmetic octic label $r=u^{-1}$ of [S4-wild](S4-wild.md) the comparison therefore asks for $g_r=\pm r^{-1}$, $h_r=-r$, $k_r=1$ in the notation there. These agree with its separate arithmetic calculation since $r^{-2}=r^2$. If that calculation uses $g_r=r$, twist its raw octic lift by $\nu_{r^2}$ to pair with this table. This preserves the standard value, center and all even-exponent columns. The other raw pairings $B$ with $J$ and $C$ with $Q$ agree after the indicated sign choices. Thus the two arguments together give the standard and equal-level comparison for all 48 centered lifts.

## 2. Three constructions

On a complete chain use a basis $e_i$ with $e_{i+8}=te_i$. Write $[m,x]$ for $e_i\mapsto x_i e_{i+m}$ with periodic digits in $\{0,1\}$. A digit set below indicates the positions with coefficient one. Let $\delta e_i=e_{i+1}$, $\gamma=\delta^{-4}$, $Y=\{0,1,2,3\}$ and
$$
 \lambda=\gamma+[-2,Y].
$$
The three parameters $\beta$ are
$$
\begin{array}{cl}
 A:&\gamma+[-3,Y]+a[-2,\{0\}],\quad a=0,1,\\
 B:&\gamma+[-1,Y],\\
 C:&\lambda+[-1,\{0,1\}].
\end{array}
$$
I allow inseparable parameter fields as in [R §§6.3–6.5](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=25). Only the chain symbols are required in constructing the fields. Write $\mathfrak P^j$ for shifts by at least $j$ and $U^j=1+\mathfrak P^j$ for $j>0$. A coefficient divisible by two can be dropped in a calculation modulo the next eight shifts.

**Fields.** Put $\rho=t\beta^2-1$. In $A,B$ its leading action is $\delta^1,\delta^3$ respectively, since the two translates of $Y$ by zero and four are complementary. In $C$ the first action is $\delta^2$ and the next digit has positions $0,1,4,5$. Hence
$$
 (\beta^2-t^{-1})^2-t^{-1}\beta
$$
has leading action $\delta^{-11}$ in $C$. Indeed the terms of degree $-12$ cancel, and the degree $-11$ coefficient adds the digit at $0,1,4,5$ to its translate by two. In each case a polynomial in $\beta$ has an invertible homogeneous initial action of degree prime to eight. Its first eight powers applied to any vector of exact grade zero have distinct grades modulo eight. Linear combinations thus have the minimum shift of their terms and invertible initial action if nonzero. The generated algebra is a totally ramified degree-eight field and equals the centralizer of that polynomial. In particular $K=F[\beta]$ is this field and the displayed chain is its ideal chain.

The action of $\lambda$ on the even and odd index spaces consists of two identical quartic actions on staggered chains. On each chain of period four the element $t\lambda^2-1$ has leading shift one. This proves the corresponding quartic field assertion. Likewise $\gamma$ gives four copies of a totally ramified quadratic line with $\gamma^2=t^{-1}$.

**Critical depths.** For $A,B,C$ the positive critical index $R=-k_0$ in chain steps is respectively $3,1,1$. In $A,B$ if $X$ preserves the chain and $[\beta,X]\in\mathfrak P^{1-R}$, then $[\rho,X]$ has shift at least $5-R$, strictly above $\rho$. In $C$ if $[\beta,X]$ has shift at least zero, the commutator of the degree $-11$ polynomial with $X$ has shift at least $-10$. In both arguments the degree-zero diagonal of $X$ must be constant since it commutes with a cyclic translation of order eight. This places $X$ in $O_K+\mathfrak P$. The bound fails one step earlier by taking the projection on one of the repeated summands of $\gamma$ in $A,B$ or of $\lambda$ in $C$. This proves the critical indices by the defining commutator criterion. The identical argument on a single period-four chain gives critical index one for $\lambda$, hence two on the period-eight chain. The quadratic parameter is minimal, of index four on the repeated chain.

Consequently the displayed parameters define simple strata of index four and full degree. The predecessor at the critical depth is $\gamma$ in $A,B$ and $\lambda$ in $C$, since the perturbation has the prescribed shift and each predecessor has strictly larger critical depth. On the quartic line the predecessor of $\lambda$ is $\gamma$. For the simple characters I use the aligned choices of [R, Lemma 6.9](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=28), successively from the quadratic line. The corresponding smaller inertial rows are $D,P$ by [Second-layer](Second-layer.md). The finite type datum at full degree is trivial over $\mathbf F_2$. The Heisenberg representation extends to $K^\times J^1$ and compact induction gives the required supercuspidals. They have torsion one and level $4/8$.

## 3. The common half-index calculation

Write $M=\operatorname{End}_{F[\gamma]}(F^8)$. In all three cases the type recursion gives
$$
 J^2=U^2,\qquad H^2=(U^2\cap M)U^3.
$$
Indeed the quadratic strict and weak half indices are three and two. The quartic step has strict index two and all remaining steps have strict index at most two. At level two the characters on $H^2$ are therefore the quadratic character multiplied by the linear trace of $\beta-\gamma$. In particular for the inducing representation $\Lambda$,
$$
 \Lambda(1+X)=\psi(\operatorname{tr}(\beta X))I\quad(X\in\mathfrak P^3).
$$
This also proves triviality of the center on all units. If $X$ has shift at least two and its degree-two symbol is periodic modulo four, the same formula holds. To check this, lift the periodic term to a sum of four possible paired elementary maps in $M$, each taking sources $j,j+4$ forward by two. Each gives a shear on the four-dimensional quadratic space, of determinant one. The quadratic character factors through the field determinant there, and the trace against $\gamma$ of a single such map is zero. Cross products of the degree-two symbols have even sum of digits by periodicity, hence vanish in the trace character against $\gamma$. Higher corrections have the strict trace formula and products with them have shift at least five.

For $x\in\mathbf F_2^8$ put $X=[2,x]$ and
$$
 A(x)=\psi(-\operatorname{tr}(\beta X))\Lambda(1+X).
$$
The preceding calculation gives
$$
 A(x)A(y)=(-1)^{f(x,y)}A(x+y),\qquad
 f(x,y)=\sum_i x_{i+2}y_i,\qquad A(h)=I\quad(h_{i+4}=h_i).
$$
The multiplication follows by retaining the grade-four product and using the strict formula. Denote the space of these periodic $h$ by $H$. In summing $A(x)^{-1}$ over a coset of $H$, the signs $(-1)^{f(x,h)}$ cancel unless $x\in H$, because $f(x,H)=0$ exactly on $H$. The full sum is thus $16 I$.

I apply the [Godement–Jacquet calculation of Eight-matrix §3](Eight-matrix.md) on $U^3$ with the inverse strict trace character. The trace dual of $\mathfrak P^3$ is $\mathfrak P^{-2}$, so the Fourier support is $\beta U^2$. The phase on $\beta(1+X)$ is $\psi(\operatorname{tr}(\beta(1+X)))$. The constant trace is zero. The higher digits cancel the inverse matrix coefficient, leaving the sum just evaluated times $\Lambda(\beta^{-1})$. Taking arbitrary inducing vectors, the functional equation identifies this operator with a positive multiple of the scalar standard factor. Unitarity fixes that multiple after removing the positive volume and the $16$. Thus
$$
 \Lambda(\beta^{-1})=W I,\qquad
 W^2/d=\theta(1+\rho)^{-1}. \tag{1}
$$
Here $\theta$ is the simple character, which acts on the principal field units by scalars. The formula extends to nonunitary twists by homogeneity.

In $B$ the shift of $\rho$ is three, with no degree-four digit, and $\operatorname{tr}(\beta\rho)$ has residue zero. In $C$ its degree-two symbol is constant one and its degree-four symbol has digits $y_i y_{i-2}$, where $y$ is the indicator of $Y$. The trace residue is the sum of these digits plus the sum of $y_i$, hence zero. In each case (1) gives $W^2/d=1$.

In $A$ the group $H^1=U_K^1 H^2$ and $\rho$ is a prime. Both extensions from $U_K^2$ to $U_K^1$ are allowed in the simple-character recursion (the character on $H^2$ is field invariant). Write $u=\theta(1+\rho)$. The degree-one and degree-two digits of $\rho$ are all ones and
$$
 r_i=y_{i-3}y_i+z_i+z_{i-4},\qquad z_i=a[i=0].
$$
As $2\rho$ has shift at least nine, the periodic-symbol formula yields
$$
 u^2=\psi(\operatorname{tr}(\beta\rho^2))=(-1)^a.
$$
Indeed the exponent modulo two is
$$
 \sum_i \left(r_ir_{i+2}+y_{i+3}(r_i+r_{i+1})+z_{i+2}\right).
$$
The third digit of $\rho$ occurs twice in the sum and cancels. The support of $r$ is $\{3\}$ for $a=0$, $\{0,3,4\}$ for $a=1$, giving the asserted parity. Thus (1) supplies four distinct inertial invariants.

## 4. Separation and exhaustion

By the matrix conductor formula and the approximation step of [Orientation §§2–3](Orientation.md), the distance to $D$ is $3/8,1/8,1/4$ in $A,B,C$. For $C$ I used the strictly larger distance $1/4$ from $P$ to $D$. The distances to $P$ are $3/8,1/4,1/8$ in the same order. These claims are unchanged by dualizing the tests since their inertial classes are self-dual. The structure function of $D$ through $1/2$ is $1/4+x/2$. For $P$ it is $5/16+x/4$ up to $1/4$, then the function of $D$. Multiplying by $8r$ gives the two columns in §1. The doubled class gives twice the $D$ answer. The other three classes meet $D$ at $1/2$ by [Second-layer §2](Second-layer.md), and therefore meet each constructed class there too. All remaining levels are unequal so the larger level gives the normalized pair Swan.

This separates all six classes. The count of torsion-one orbits in [Geometry-route (1)–(2)](Geometry-route.md) is $2^3-2=6$, proving exhaustion without a rank-eight correspondence.

## 5. The other test values

I use the split calculations [R (7.3)–(7.4), (7.9), (7.12)–(7.13)](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=38) and [R 18.18–19](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=125). The tame case follows by replacement by $r-1$ trivial lines and the unramified center, as in [Binary-two §2](Binary-two.md).

For $B_*$ take the comparison with the generic product of two $D$'s. The character $\xi$ in R 18.18(iii) is unramified on the quadratic parameter field and depends only on the replacement. Testing first with a trivial line, the resulting ratio is one since both standard values are one. The evaluation is at $\gamma^{-1}$, a quadratic prime, so $\xi$ is trivial. This proves the $V^2$ formula against every disjoint class, by the proposition and the functional equation.

**Deeper tests.** Write $P_\beta(X)=X^8+\sum b_jX^{8-j}$. The bounds $v_F(b_j)\ge-\lfloor j/2\rfloor$ improve strictly for $j=2,4,6$, since the leading graded polynomial is $(X^2-t^{-1})^4$. Thus put
$$
 (k_1,\ldots,k_8)=(0,0,1,1,2,2,3,4),\qquad v_F(b_j)\ge-k_j .
$$
For $y=w/r\ge2/3$ we have $(j-1/2)y>k_j$ for every $j$ and $(j-1)y>k_j$ for $j\ge2$. Therefore [Separated §§2–4](Separated.md) applies with the nilpotent comparison at $b=1/2$ to the weak rows, graph characters and reverse translation, including repeated tests. For the forward translation write $\sum d_i X^i$ for the polynomial of the dualized test. The increment $\sum_{i\ge1}(d_i/d_0)\beta^i$ has shift at least $\min_i(\lceil iy\rceil-i/2)\ge1/2$ in ground units. Equality can occur only for $i=1,3$. Its strict character is one, because the only possible residues come from scaled traces of $\beta^2,\beta^4$ with scalar leading actions on eight binary grades. This proves the stated equality with $W(L)^8$.

**Other scalar meetings.** For the two shallower wild tests and the $B_j$, let $A'$ denote the companion of the dualized test on its field and let $P_{A'}$ be its polynomial. At the scalar meeting $y=1/2$ the graded relations are coprime. All powers weights lie in $\tfrac12\mathbf Z$, so the weak and strict groups at $y/2$ agree. The two linear actions in the reverse integral cancel the additive graph phase as in [S3-shallow §3](S3-shallow.md). The monic frame contributes one since the two companions used here have trace zero. The translations act on the initial spaces by (7.4), giving
$$
 W(\pi\times L)I=\Lambda(P_{A'}(\beta))^{-1}\Lambda_{A'}(P_\beta(A')) .
$$
Here the first translation is scalar by the evaluations below and the second type has dimension one.

For the Swan-one tests take $P_{A'}=X^r-X-t^{-1}$ as in S3-shallow. The unit after division of $P_{A'}(\beta)$ by $\beta^r$ has shift $>1/2$ except for $t^{-1}\beta^{-3}$ at $r=3$. The latter contributes one by the even trace of the leading $t^{-1}\beta^{-2}$. In $P_\beta(A')/b_8$ all positive powers have shift $>1/r$ since their coefficients have valuations $\ge\lceil i/2\rceil$, strictly improved at $i=2,4,6$. This gives $W^r$.

For $B_j$ use the index-one model of [Standard §2.1](Standard.md), $(A')^2=[c]/t$, with residue character $\xi_j^{-1}$ since this slot is dualized. Then $P_{A'}=X^4+t^{-1}X^2+t^{-2}$. The unit $t^4P_\beta(A')$ has residue $1+c^4=c^2$. After removing its residue lift, the principal unit contributes one. Indeed the only possible trace in grade zero comes from odd powers of $A'$ multiplied by $A'$, with each resulting integral scalar on the two-dimensional space over the unramified quadratic field having even trace. Thus the second action is $\xi_j(c^2)^{-1}=\zeta^j$.

The first translation after multiplication by $t^2$ is $1+\rho+\rho^2$ modulo terms of shift at least eight. In $B,C$ its value is one by §3 and the trace formula for $\rho^2$. In $A$ divide by $1+\rho$ to obtain $1+\rho^2-\rho^3+\rho^4$ modulo shift five. The character of this last unit is $-u^2$. Indeed $\operatorname{tr}(\beta\rho^4)$ has even leading trace, while $\operatorname{tr}(\beta\rho^3)$ has residue $3\sum r_i+\sum y_i=1$ in the notation of §3. The first inverse action is therefore $(-u^3)^{-1}=-u$, proving the last row.

## 6. Raw lifts and orientation

For comparison with [the arithmetic models](S4-wild.md) I obtain the following **before** centering, taking $P_0$ self-dual with center $\eta$ as in [Four-revisited](Four-revisited.md).

| Split model | $d$ | $W$ | One odd-exponent test, after choosing a sign |
|---|---:|---:|---:|
| $A_u$ | $u$ | $u^{-1}$ if $u^2=1$, otherwise $-1$ | $W(\pi\times D)=u$ |
| $B$ | 1 | 1 | $W(\pi\times D)=1$ |
| $C$ | 1 | $-1$ | $W(\pi\times P_0)=1$ |

The sign here is the unramified quadratic twist, which preserves center and standard value. Center by twisting by $\nu_z$ with $z^8=d^{-1}$. The $A_u$ label forced by the arithmetic $M_r$ is $u=r^{-1}$, and the two other patterns force $B$ against $J$, $C$ against $Q$. These assignments at the standard factor do not by themselves identify all the remaining pair values.

**Grade two.** In §3 put $A_i=A(e_i)$, using binary coordinate vectors. Then $A_{i+4}=A_i$, and the four generators are involutions anticommuting at opposite positions of a four-cycle and otherwise commuting. Use the real model
$$
 A_0=Z\otimes I,\ A_1=I\otimes Z,\ A_2=X\otimes I,\ A_3=I\otimes X
$$
with $Z=\operatorname{diag}(1,-1)$ and $X$ the exchange matrix. These generate the full matrix algebra of degree four. There can be a multiplicity space. A field element of shift $s$ conjugates $A_i$ to $A_{i+s}$ exactly. The leading symbol rotates, the higher terms are absorbed by the strict formula and the normalizing trace is unchanged because the conjugating element commutes with $\beta$. Rotation by one is implemented by
$$
 T=(H_2\otimes I)\operatorname{Swap},\qquad
 H_2=2^{-1/2}\begin{pmatrix}1&1\\1&-1\end{pmatrix},\qquad T^4=I .
$$

**Model $A$.** Here $J^1=U_K^1 U^2$, so there is no multiplicity. Choose $\Lambda(\rho)=T$ by unramified twist. Set $g=\beta\rho^4$. I give some digit checks below using a mask $\sum_i x_i2^i$ to specify each symbol $[m,x]$. Multiplication of symbols of shifts $m,n$ uses the digit $x_{i+n}y_i$ at position $i$.

| $a$ | $\rho$ at shifts $1,2,3,4$ | $g-1$ at shifts $1,2,3,4$ |
|---|---|---|
| 0 | $255,8,0,0$ | $255,8,0,0$ |
| 1 | $255,25,8,0$ | $0,255,149,12$ |

Thus $\theta(g)=u$ for $a=0$, while for $a=1$ the grade-two formula gives $-1$ by multiplying the displayed digits by $\beta$ and taking trace. Since $T^4=I$, we obtain $W=\theta(g)^{-1}$ and then $d=u$ by (1).

For the $D$ test take the quadratic companion $\gamma$ on one copy with $\gamma^2=t^{-1}$. The inducing character has real values and takes $\gamma$ to one by the standard formula. At separation $y=3/8$ the two translations of R are $t^{-1}\rho$ and $P_\beta(\gamma)$. The first inverse action is $uT^{-1}$ and the second action is real. All other contributions to the ratio in R (7.9), (7.12)–(7.13) are real with a real choice of initial Whittaker rows. Here are details of the latter assertion. On the first side the group at the critical endpoint has weak cut $y/2=3/16$, hence it lies in $U^2$, which acts by real matrices. On the way up to that endpoint the initial Whittaker functional can be taken real by R Lemma 7.3. Indeed for a cut just below $y$ the weak group is $U^2$ and the upper character there is real, so its defining linear equations are real. On the quadratic side the inducing character is already real. The successive evaluations (7.4) preserve reality, since each upper element in a weak group has integral superdiagonal sum in the additive character. Equivalently the trace of the companion times its increment has shift at least $-1/2$ and therefore integral trace. The graph exponent in (7.13) has shift at least $-y/2$ by (7.11), also giving integral trace. The translations can be evaluated on the initial spaces by (7.4). Choose real vectors giving a nonzero forward evaluation, possible because the translated operators are invertible. Thus the phase is $\pm u$, and the quadratic twist selects $u$.

**Model $B$.** The grade-one part of $J^1$ is already in $H^1$ and is represented by the four quadratic shears $1+X_j$, with $X_j=[1,\{j,j+4\}]$, $0\le j<4$. Their values are real by the quadratic determinant formula and the linear perturbation. Thus the grade-two model again has multiplicity one. Choose a field prime acting by $T$. This gives a real representation since the field units are principal. In particular $W=\pm1$ and $\Lambda(\rho)^4=I$, as the action of $\rho$ is a real scalar sign times $T^3$. The unit $\beta^3\rho^4$ differs from one only in shifts divisible by three through shift four. Its character is one by the strict trace formula, since neither term of $\beta$ pairs with shift three. Hence $W^3=1$. The stated center follows from (1). The resulting self-dual lift has a real sign against $D$ by the functional equation, and the odd pair Swan selects the positive sign.

**Model $C$.** The grade-one quotient requires a second calculation. Here $J^1$ is generated by $U^2$ and the four shears above, whereas the degree-one symbols in $H^1$ have period two by the quartic centralizer. Put
$$
 L_j=\psi(-\operatorname{tr}(\beta X_j))\Lambda(1+X_j).
$$
These commute with the $A_i$. Indeed the commutator with $1+[2,x]$ has shift at least three. In its trace against $\beta$ only $\gamma$ contributes, and through degree four the terms are the additive commutator and a multiple of $X_j[2,x]X_j$, both of trace zero against $\gamma$ because $X_j$ commutes with $\gamma$ and squares to zero.

Each $L_j$ is an involution. Two neighboring $L_j$ anticommute, and opposite ones commute. The product correction of two shears is a quadratic-linear increment in $H^2$, so the trace contribution from $\gamma$ vanishes by periodicity and the degree $-2$ part of $\beta$ gives exactly one for the forward consecutive product and zero for the reverse. Moreover $L_0L_2=L_1L_3=I$. For the even-source pair the combined shear intertwines the quartic copies identically. For the odd-source pair replace the shift by the quartic prime $t\lambda^2-1$ in the map from the odd copy to the even copy, identifying corresponding bases. This makes the map quartic-linear and changes only odd shifts of degree at least three. The correction has zero strict trace since $\beta$ has no degree $-3$ term. Both quartic shears have determinant one over the quartic field and the last linear perturbation cancels the normalization. This proves the two identities.

We may therefore take $L_0=L_2=Z,\ L_1=L_3=X$ on an additional two-dimensional space. These factors and the grade-two operators generate the full inducing action on $J^1$ by irreducibility. Put $\tau=\rho^2-t\beta$, of shift five. Its action rotates the $A_i$ by one and it interchanges $Z,X$ without sign. For an explicit sign check put $D_j'=\tau X_j\tau^{-1}-X_{j+1}$, indices modulo four. The following are the grade-two and grade-three masks of $D_j'$ in order $j=0,1,2,3$,
$$
 (34,160),\quad (0,81),\quad (68,168),\quad (0,80).
$$
They follow by multiplication with the masks of $\tau$ at shifts $5,6,7$, namely $255,34,143$. The degree-two corrections are periodic. The correction to the normalized conjugation is thus the sign of $\operatorname{tr}(\beta D_j'X_{j+1})$, since the linear trace cancels. All four residues vanish by the displayed digits.

Consequently $\tau$ acts up to scalar by $T\otimes H_2$. Choose the prime $\tau^5/t^3$ to act by this same operator, as the fifth power implements the same conjugation. The entire model is real, and $\Lambda(\tau)^4=I$ by the fourth power of the intertwiner and reality. Finally set $g=\beta^5\tau^4$ and $Q=\prod_{j=0}^3(1+X_j)$ in increasing order. Direct multiplication gives the masks through grade four
$$
 g-1:\ (255,221,196,191),\qquad
 Q-1:\ (255,136,0,0),\qquad
 gQ^{-1}-1:\ (0,85,110,136).
$$
The grade-two formula gives $\Lambda(gQ^{-1})=I$. Also $\Lambda(Q)=-I$ since $ZXZX=-I$ and the four normalizing traces have even sum. Hence $W^{-5}=-1$. Reality gives $W=-1$, so $d=1$ by (1). Self-duality gives a sign against $P_0$, selectable by the unramified quadratic twist since the pair Swan is eleven.

## 7. Three remaining signs over the quadratic line

I get the following additional matrix values on the raw lifts of §6,
$$
 \boxed{
 W(A_u\times P_0)=1,\qquad W(B\times P_0)=1,\qquad W(C\times D)=1 .
 }
$$
Here $A_u,B,C$ denote the corresponding representations. I give details of the finite calculation for review. In particular the smaller space at the meeting need not have its initial field norm.

Write $R(X)=X^2-t^{-1}$, $P_\lambda=R^2-t^{-1}X$. For the second, dualized parameter $\alpha$ I use $\lambda$ on a single quartic copy for $P_0$, and $\gamma$ on a single quadratic copy for $D$. Direct characteristic polynomials by expansion in the basis of §2 are
$$
\begin{array}{cl}
 A:& R^4-t^{-3}X(tX^2)^a,\\
 B:& R^4-t^{-1}X^3,\\
 C:& P_\lambda^2-t^{-1}X^2R.
\end{array}
$$
These are identities over the integers in $t^{-1}$, before reduction. For example one can expand by choosing in each column either the diagonal $X$ or one of the indicated negative shifts, retaining selections with distinct targets and multiplying by the permutation sign and by $t^{-1}$ for each wrap.

### 7.1. Meeting spaces and the reverse integral

Use R §§7.2–7.5 with $X,Y$ the large and small spaces. The common approximation is $\gamma$. At separation $y$ use the ordered blocks $(R^i,XR^i)$ of weights $iw,iw-1/2$ with $w=-1/2-y$ as the quadratic last-coefficient functional has degree $1/2$. Here in the ordered blocks $X$ is the polynomial variable. The change to ordinary powers is upper unitriangular. The $A$ meeting has $y=3/8$, $w=-7/8$. The other two have $y=1/4$, $w=-3/4$.

On either square and on the rectangle the weak increments have shift at least $1/4$. Indeed the weak group for the quadratic coefficient already contains the full lattice at $1/4$ by its minimality, and no shift in $[y/2,1/4)$ occurs on the indicated grids. On shifts strictly above $1/4$ the actions are the linear traces against the respective companions by the quadratic strict formula and the perturbation rule. Define normalized row evaluations at the meeting, for the two successive projected vectors $u_X,u_Y$ of R (7.4), by
$$
 f_X(p)=\psi(-\operatorname{tr}(\beta p))
       \lambda_X(\pi_X(1+p)u_X)
$$
and similarly $f_Y(q)$ with $\alpha$. Normalize the two Whittaker values to one. Each $f$ depends only on the grade-$1/4$ symbol. Write $p_U,p_L$ for the strictly upper and lower parts of that symbol in **quadratic blocks**. There is no diagonal block of this grade. Once $f_X,f_Y$ equal one on the lower symbols being used, upper elimination gives
$$
 f_X(p)=\psi(-\operatorname{tr}(\beta p_U p_L)),\qquad
 f_Y(q)=\psi(-\operatorname{tr}(\alpha q_U q_L)). \tag{2}
$$
Indeed upper unipotents give exactly their Whittaker traces and multiplying the two factors adds $p_U p_L$ in grade $1/2$. Terms of higher grade disappear. In the quadratic terms only the leading repeated $\gamma$ contributes.

I verify the lower-symbol assertion and the choices of vectors.

* For $B$ the first critical depth is $1/8$. Every lower block of grade $1/4$ at $y=1/4$ has strictly higher grade as the cut decreases on the same quadratic interval. Its initial action is therefore the strict trace. R (7.4) gives the normalized value one throughout.
* For $A$ the meeting is the first critical depth. In eighths the initial powers blocks have residues $(0,4),(1,5),(2,6),(3,7)$. Thus the grade-$1/4$ lower directions act after normalization by $A_0,A_1$ from §6 and the upper by $A_2,A_3$. There is no quadratic correction within the lower directions because their products vanish on grades. Use the joint positive $Z$ eigenvector $|00\rangle$ in the model of §6. The Whittaker row on this factor is proportional to the uniform row by the upper $X$ eigenconditions. Its value is nonzero, and the ratio for applying $T^{-2}=H_2\otimes H_2$ is positive.
* For $C$ the smaller parameter is $\gamma$, so the map $L'$ of R (7.11) kills every block but the first. In $p=vL'$ the only possible leading blocks map block zero into blocks one and three. Change the latter block using $R^3=P_\lambda R+t^{-1}XR$ and reduce within the blocks. Equivalently use the ordered basis
$$
 1,\beta,R,\beta R,P_\lambda,\beta P_\lambda,RP_\lambda,\beta RP_\lambda
$$
evaluated at $\beta$. This is a filtered change at $1/4$ by R §7.2. The component in the last quartic block gains strictly positive shift when returning to the initial norm because the quartic block weight increases by $1/8$. Its normalized action is one by (7.4) and the strict trace. The component from the first quadratic block into the second acts on initial grades by $A_0$. In fact the initial basis residues in eighths are $(0,4),(2,6),(5,1),(7,3)$, since $R(\beta)$ and $P_\lambda(\beta)$ have shifts $-6,-11$ in chain steps. As for $A$, the upper directions realize $A_2,A_3$, so the Whittaker row on the grade-two factor is proportional to the uniform row. Take $|00\rangle$ on that factor and a vector with nonzero remaining row value on the additional factor of §6. This gives the required lower value and a positive ratio under $(H_2\otimes H_2)\otimes I$.
* On $Y$ for $D$ and for $P_0$ at $3/8$ the grade-$1/4$ space is zero. In the latter case the weights have residues $0,4,1,5$ in eighths. For $P_0$ at $1/4$ there are the two quadratic blocks with residues $(0,2),(1,3)$ in quarters. The grade-one generators in period four, normalized by the trace of $\lambda$, have opposite generators equal by the quadratic shear determinant, and neighboring generators anticommute by the grade-two product. Thus one has $Z$ on the lower generators, $X$ on the upper, and can take the positive $Z$ eigenvector with nonzero Whittaker value. This is also the period-four version of the calculation in §3. In particular the same Fourier cancellation in period four gives $\Lambda_{P_0}(\lambda^{-1})=W(P_0)I=-I$.

The use of initial coordinate grades in these verifications is legitimate because a homogeneous vector of a given grade in a complete binary chain has unique nonzero symbol. Passing to a different lift of the same grade-$1/4$ map changes only the strict trace, already divided out in $f$. In using R (7.4) the blocks going back along an interval that gain shift are lower, so they remain in every preceding weak group there.

Let $T'=P_\alpha(\beta)$, $S=P_\beta(\alpha)$. In all three cases $S$ acts by a scalar on the initial smaller space, as evaluated below. Its inverse can be moved to the initial vector in R (7.13) since it translates the terminal lattice, commutes with the companion and normalizes the projectors. More explicitly, its action on the projected vector is scalar, and on the terminal weak orbit one uses conjugation by $S^{-1}$. For $Y$ of zero grade-$1/4$ space only the strict trace occurs. For $P_0$ at $1/4$ there has been no propagation beyond the first critical depth and the scalar acts on the entire inducing space.

Now put $p=vL'$ and $q=L'v$ in the reverse integral. The linear traces cancel the graph phase exactly. Inverting $1+q$ adds $\operatorname{tr}(\alpha q^2)$ in the exponent, so by (2) the remaining signs on the rectangle have exponent modulo two given by
$$
 \operatorname{tr}\big(\alpha q^2-\beta p_U p_L-\alpha q_U q_L\big). \tag{3}
$$
For $A$ this vanishes. Indeed $q$ has no grade-$1/4$ symbol and the leading $p$ maps only the first two blocks into the last two. For $C$ it vanishes by the single source block and the absence of a leading $q$. For $B$ it is a bilinear form in two disjoint sets of binary variables, hence the sum of signs is strictly positive. To see this, divide the coordinates of $v$ of grade $1/4$ according as their source grade in quarters is even or odd. The leading $L'$ preserves grades, including its contributions from blocks two and three when reducing $R^2=t^{-1}\alpha$ on $Y$. Each of $p,q$ therefore flips parity, and splitting into upper and lower blocks preserves the two sets of variables. The leading $\gamma$ preserves parity. Each trace term in (3) thus contains one variable of each kind. Summation over either set leaves a positive multiple of the kernel size. Higher digits have common positive volume. This establishes the positive sign of the reverse integral after removing the smaller translation.

### 7.2. Translation values

The monic frame signs are trivial by zero traces. All volume and determinant moduli are positive. By R (7.4), (7.9), (7.12) and the preceding evaluation, only the phase of the initial $T'^{-1}$ row and the scalar $S$ remain.

* In $A$,
$$
 T'=t^{-2}\rho^2(1-t\beta/\rho^2),\qquad
 S=t^{-3}\lambda\big(t\lambda-(t\lambda^2)^a\big).
$$
The first parenthesis acts trivially. Its increment has shift two with periodic symbol, and the relevant trace is that of $(1+\rho)/\rho^2$. Modulo $\mathfrak p$ the traces of $\rho^{-2}$ and $\rho^{-1}$ agree, since the latter is integral and twice the second elementary symmetric coefficient of $\rho^{-1}$ vanishes modulo $\mathfrak p$. This coefficient is integral by the valuation $-1/8$ of all conjugates. The inverse large row thus has phase $u^2$ by the positive ratio for $T^{-2}$. On the quartic space the scalar of $t^{-3}\lambda$ is one. The term $t\lambda$ inside the parentheses has shift two in period four and contributes one by the strict trace of $t\lambda^2$. Thus $S$ has scalar $(-1)^a$ since $t\lambda^2$ acts by $-1$. The product is one.
* In $B$,
$$
 T'=-t^{-1}\beta(1-\rho^2/(t\beta)),\qquad
 S=-t^{-1}\lambda^3(1-(t\lambda)^{-1}).
$$
Here the second expression can equivalently be written $t^{-2}\lambda^2(1-t\lambda)$. The first correction is of shift two, with trace against $\beta$ given up to sign by $t^{-1}\operatorname{tr}(\rho^2)$, of zero residue since the only shifts of $\rho$ through degree six are three and six. The second correction in the equivalent expression is trivial just as for $A$. Both scalar actions equal one.
* In $C$, $T'=t^{-1}\rho$, $S=t^{-3}$. In the notation of §6 the unit $h=t\rho/\tau^2$ has masks $0,255,51,243$ at shifts one through four after subtraction of one. Its grade-two formula gives $\theta(h)=1$. Hence $\Lambda(\rho)$ acts as $(H_2\otimes H_2)\otimes I$ by §6 and the center. The large inverse row has positive phase, and $S$ acts trivially.

This finishes the three signs. Together with §§5–6 these are formulas for all matrix tests through rank four. They depend on the local inputs and the displayed calculations, which still merit independent review. The comparison in §1 uses the separate arithmetic calculations for standard and equal-level tests.
