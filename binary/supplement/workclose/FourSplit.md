# Swan four on the split side

We establish the three disputed phases in [S4-types §§5–7](../S4-types.md) and the other needed split values. The calculation is local. We use the three strata, character restrictions and conductor calculation of §§2–4 there. For the integral we use [Ueda R, §§7.1–7.5, printed pp. 35–42](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=37), including Lemma 7.1, the two changes of coordinates in §7.2, Lemma 7.3 and (7.3)–(7.4), (7.9), (7.11)–(7.13). For repetitions we use [R, Proposition 18.18 and the occurrence argument for 18.19, pp. 125–130](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=127). These are split statements. We use no rank-eight correspondence.

The main point requiring extra care in the draft is the change of basis in $C$. It changes the **source** as well as the target of the lower rectangular map. The new source introduces two further blocks. We compute both in §3 below.

## 1. Normalization and operators

Use $k_F=\mathbf F_2$, prime $t$, additive character of conductor ideal $(t)$, unitary lifts, and $W$ at $1/2$. Put $\delta e_i=e_{i+1}$ on the period-eight chain $e_{i+8}=t e_i$, $\gamma=\delta^{-4}$, $E=\{0,1,2,3\}$. A shift carrying $e_i$ to $e_{i+j}$ on sources $I$ only is denoted by $[j,I]$. The three coefficients are
$$
 A:\ \gamma+[-3,E]+a[-2,\{0\}],\qquad
 B:\ \gamma+[-1,E],\qquad C:\ \lambda+[-1,\{0,1\}],\qquad
 \lambda=\gamma+[-2,E].
$$
Here $a=0,1$. We use $\beta$ for the large coefficient, $\rho=t\beta^2-1$, $R=X^2-t^{-1}$ and $P=R^2-t^{-1}X$. On one quartic summand $\lambda$ has polynomial $P$. The large polynomials, respectively, are
$$
 R^4-t^{-3}X(tX^2)^a,\qquad R^4-t^{-1}X^3,\qquad P^2-t^{-1}X^2R .
 \tag{1}
$$
They can be checked by substitution over the Laurent integers. The degrees are exact by the full field assertions of S4-types §2. On the smaller side use the self-dual $D$ of coefficient $\gamma$ on one quadratic line, $W(D)=d_D=1$, and $P_0$ of coefficient $\lambda$ on one quartic line, $W(P_0)=d_{P_0}=-1$. Write $d$ for the central character at $t$.

We recall the small matrix argument to specify all signs of the field actions. For $p$ of shift at least two in eighths, remove $\psi(\operatorname{tr}\beta p)$ from $\Lambda(1+p)$. The result depends only on the degree-two symbol $x$ and is denoted by $A(x)$. By the strict trace and the quadratic shears, the product sign on $x,y$ is $(-1)^{\sum x_{i+2}y_i}$ and a four-periodic $x$ acts trivially. Thus the coordinate involutions at $0,1,2,3$ are
$$
 Z\otimes1,\quad 1\otimes Z,\quad X_0\otimes1,\quad 1\otimes X_0,
$$
repeated at $4,5,6,7$, up to a common multiplicity space. Here $Z=\operatorname{diag}(1,-1)$, $X_0$ exchanges the two entries, $H=(Z+X_0)/\sqrt2$. A field translation by one rotates these four operators by one, implemented by $T=(H\otimes1)\operatorname{Swap}$. Indeed conjugation rotates their leading symbols and preserves the entire trace. We have $T^2=H\otimes H$, $T^4=1$. The standard factor satisfies
$$
 \Lambda(\beta^{-1})=W I,\qquad W^2/d=\theta(1+\rho)^{-1}.
 \tag{2}
$$
In the Godement–Jacquet calculation on the strict group of shifts at least three, support is $\beta U^2$ and $\operatorname{tr}\beta=0$. In the sum of inverse normalized operators on $U^2/U^3$, translation by four-periodic symbols cancels every coset except the periodic one, which contributes $16I$. This gives (2) with positive volume, as in S4-types §3.

On the single quartic chain the corresponding degree-one generators are $Z,X_0,Z,X_0$. A real lift takes the prime $s=t\lambda^2-1$ to $\pm H$. The analogue of (2) holds with periodic sum $4I$. Both $s$ and $\lambda s^2-1$ have constant degree-one symbol, and their traces against $\lambda$ have residue one. In the repeated chain each trace has diagonal residue mask $207$ with three entries on either parity. Thus $\Lambda(\lambda)=-1$ and $\Lambda(t\lambda^2)=-1$, proving the asserted raw standard and central signs. The choice of $\pm H$ is immaterial for the even pair Swans below. The sign can be fixed by $W(P_0\times D)=1$. On the quadratic line $\Lambda_D(\gamma)=1$ by the index-one standard calculation.

### Raw large lifts

* In $A$, $J^1=U_K^1 U^2$ for $K=F[\beta]$. The field principal units act by scalars, so the four-dimensional factor has no multiplicity. Choose $\Lambda(\rho)=T$. Put $u=\theta(1+\rho)$, so $u^2=(-1)^a$ by the trace on $1+\rho^2$. Through shift four $\beta\rho^4$ equals $1+\rho$ for $a=0$. For $a=1$ its increment has masks $(0,255,149,12)$ with trace residue one against $\beta$. Here a mask is the sum of $2^i$ over sources. Consequently $W=u^{-1}$ if $a=0$, $W=-1$ if $a=1$, and $d=u$.
* In $B$ the additional generators of $J^1$ are the quadratic shears $1+X_j$, $X_j=[1,\{j,j+4\}]$, $0\le j<4$. They are in $H^1$ with real trace values. Thus the grade-two factor is again irreducible and choosing a prime to act by $T$ gives a real model. Now $\Lambda(\rho)=\pm T^3$ and $\beta^3\rho^4$ is a unit with trivial strict trace, as its only possible nonconstant shift through four is three. Hence $W^3=1$ and $W=d=1$ by reality and (2).
* In $C$ write $L_j=\psi(-\operatorname{tr}\beta X_j)\Lambda(1+X_j)$. The $L_j$ commute with the degree-two factor. In the commutator the terms through degree four are an additive commutator with $X_j$ and a term containing $X_j$ on both sides. Their traces against $\gamma$ vanish by $[\gamma,X_j]=0$ and $X_j^2=0$, and the lower terms of $\beta$ cannot contribute. The $L_j$ square to one. Consecutive generators anticommute by the single contribution of $[-2,E]$ against a consecutive product, with all products periodic and hence invisible against $\gamma$. Opposites have product one. The even pair is a quartic shear and the odd pair becomes one on replacing its inter-copy shift by $s$. The difference has odd shifts at least three, the maps have the same source and target summands, and the strict trace of the difference vanishes. The quartic determinant of each shear is one, leaving just the perturbation already divided out. Thus the additional factor is $Z,X_0,Z,X_0$ in order, with no further multiplicity by generation of $J^1$ and irreducibility.

For $C$, $\tau=\rho^2-t\beta$ has shift five. The differences $\tau X_j\tau^{-1}-X_{j+1}$ have masks at shifts two and three
$$
 (34,160),\quad(0,81),\quad(68,168),\quad(0,80).
$$
The first masks are periodic. For each difference $D_j$ the remaining sign after trace normalization is $\psi(\operatorname{tr}\beta D_j X_{j+1})=1$, by multiplying the second mask by the indicated shear. This uses $(1+X_{j+1})^{-1}=1-X_{j+1}$. Hence $\tau$ acts up to scalar by $T\otimes H$. Choose the prime $\tau^5/t^3$ to act by $T\otimes H$, possible by the same conjugation. All generators are real, so $\Lambda(\tau)=\pm T\otimes H$. Write $Q=\prod_{j=0}^3(1+X_j)$ in increasing order. The increment of $\beta^5\tau^4 Q^{-1}$ has masks $(0,85,110,136)$ and trace residue zero against $\beta$. The four normalizing traces sum to zero modulo $t$, so $\Lambda(Q)=-I$ by $ZX_0ZX_0=-I$. Hence $W^{-5}=-1$, and reality and (2) give $W=-1,d=1$. Also
$$
 h=t\rho/\tau^2,\qquad h-1:\ (0,255,51,243),\qquad
 \theta(h)=1,\qquad \Lambda(\rho)=(H\otimes H)\otimes I .
 \tag{3}
$$
The trace checks and (1) are reproduced below. All reduced digits here are valid also in mixed characteristic. A factor of two increases a shift by at least eight. The leading cancellations in $\rho$ are exact over the integers, and in $\tau$ the potential carry at shift four enters no earlier than shift twelve, outside the four relative digits needed even after inversion.

## 2. The meeting and the reverse phase

Write $\alpha$ for the coefficient of the second representation in R. Its dual is the requested test. For $D,P_0$ use the models above by self-duality. For $A$ against either of them take $y=3/8$. For $B$ against $P_0$ and $C$ against $D$ take $y=1/4$. At these cuts the common approximation is quadratic. Use the block basis $(R^i,XR^i)$ with weights $iw,iw-1/2$ and $w=-1/2-y$, as prescribed in R §7.2. These are the separation cuts by (1). In $A$ the nonzero constant term survives in the first graded relation while the second relation is a pure block power. In $B$ the large relation is the pure power and the quartic test has nonzero constant block. In $C$ the large relation is the square of the quartic relation and $D$ has block relation $R$.

In the two squares and the rectangle the weak lattice is precisely the set of shifts $\ge1/4$. The minimal quadratic coefficient admits that entire lattice and there are no shifts in $[y/2,1/4)$ on the stated grids. Shifts $>1/4$ act by the full linear trace on the projected vectors. In R (7.12)–(7.13) put
$$
 T'=P_\alpha(\beta),\quad S=P_\beta(\alpha),\quad p=vL',\quad q=L'v,
$$
where $L'$ evaluates the large powers at $\alpha$ and $v$ ranges over the weak rectangle. Normalize both rows to one on the chosen vectors. The translations commute with the projectors by R (7.4). In all four comparisons $S$ acts by a scalar on the initial space. For $P_0$ at $1/4$ this is the meeting space. Otherwise the smaller square has no degree-$1/4$ symbol, so all weak increments there act by strict trace and one can first remove $(1+q)^{-1}$ on the vector.

For a weak increment $p$ divide its row evaluation by $\psi(\operatorname{tr}\beta p)$, and similarly for $q$. The normalized function depends only on the $1/4$ symbol, since multiplying a strict correction by a weak entry has degree $>1/2$. No diagonal quadratic block has that grade. Denote the strictly upper and lower block parts of the symbol by $p_U,p_L$. When the normalized lower value equals one, the normalized full value is
$$
 \psi(-\operatorname{tr}\beta p_U p_L).
$$
Indeed the upper factor acts by its Whittaker character and the strict correction to the product of upper and lower factors contributes precisely this sign. The linear traces in (7.13) cancel its additive graph character by cyclicity. The inverse in the second factor leaves the quadratic term $\operatorname{tr}\alpha q^2$. Thus the reverse phase after removing $S^{-1}$ is the sign sum with exponent
$$
 \operatorname{tr}(\alpha q^2-\beta p_U p_L-\alpha q_U q_L)\pmod t .
 \tag{4}
$$
Only $\gamma$ on the graded quadratic blocks contributes in these products. In $C$ we will also check the formula in the changed basis. The frame factors are one by zero traces, the central sign of R (7.9) is one, and all measures and moduli are positive.

## 3. Lower values and explicit sums

In an initial complete binary chain, changing a lift of a given degree-two map changes only its divided-out strict trace. We write $|0\rangle$ for the positive $Z$ eigenvector and $\langle+|$ for the uniform positive $X_0$ eigenrow.

**The two $A$ comparisons.** The initial residues in eighths are $(0,4),(1,5),(2,6),(3,7)$. On the large space the lower degree-two symbols give $Z\otimes1,1\otimes Z$ and the upper symbols give $X_0\otimes1,1\otimes X_0$. There is no need to move past the first critical depth. Take $|00\rangle$, with row proportional to $\langle++|$ by Lemma 7.3 and the upper Whittaker conditions. On the smaller space there is no degree-two symbol. The leading $L'$ kills the blocks beyond the test length, since $R^2=t^{-1}\alpha$ has strictly greater shift than $2w$ for the quartic and $R=0$ for the quadratic. Thus $p$ maps only the first two blocks into the last two. Its lower value is one and (4) vanishes. The sums are $16$ for $P_0$ and $4$ for $D$.

**The $B$ comparison.** Each lower block at the meeting gains strictly positive shift when taken back on the quadratic interval to $1/8$. It remains in every weak group and is strict there, so (7.4) gives lower value one. On $P_0$ the corresponding residues in quarters are $(0,2),(1,3)$, with $Z$ on the lower and $X_0$ on the upper symbols. Use $|0\rangle$ with row $\langle+|$.

To compute (4) set the graded $t$ to one after fixing all shifts. Write $J=X_0$ on a quadratic block. With $U,V,M,N$ arbitrary binary diagonal two-by-two matrices the leading rectangle and graph are
$$
 v=\begin{pmatrix}0&UJ\\V&0\\0&M\\NJ&0\end{pmatrix},
 \qquad L'=\begin{pmatrix}I&0&J&0\\0&I&0&J\end{pmatrix}.
$$
This includes the last two blocks since $R^2=t^{-1}\alpha$ survives here. Multiplication in (4) gives
$$
 (\operatorname{tr}U)(\operatorname{tr}V+\operatorname{tr}N)
       +(\operatorname{tr}M)(\operatorname{tr}N).
$$
For example $q_{01}=UJ+JM$, $q_{10}=V+JNJ$, and the four upper-lower loops of $p$ have pairs $01,03,12,23$. The two mixed $V,M$ terms cancel and the displayed bilinear form remains. Summing first over $U,M$ forces $\operatorname{tr}V=\operatorname{tr}N=0$. The sum is $64$, with $160$ positive and $96$ negative signs.

**The $C$ comparison and the source correction.** In the quadratic frame $q$ has no leading symbol and $p$ maps only block $0$ to $1,3$. For transport to the starting norm change to the monic frame
$$
 (1,X,R,XR,P,XP,RP,XRP).
$$
On graded quartic blocks the change of coordinates and its inverse both have matrix
$$
 G=\begin{pmatrix}I&\operatorname{diag}(J,J)\\0&I\end{pmatrix}.
$$
Indeed the lower term of $P=R^2-t^{-1}X$ survives and $X^2$ inside a coefficient reduces to $t^{-1}$ on grades. The same formula holds one block later for $RP$. Thus the corrected symbol is $G^{-1}pG$. The possible positions are now $10,30,12,32$ with target written first. The new upper position $12$ is evaluated by the Whittaker character. The new lower position $32$ must be retained. All four maps have even source block and odd target block, so every product of two vanishes on grades, including the upper-lower correction.

On the earlier quartic interval the $30$ entry gains $1/4-c$ in shift at cut $c<1/4$ and reaches strict trace. Entries $10,32$ keep their shifts. The initial basis has residues $(0,4),(2,6),(5,1),(7,3)$ in eighths. Hence these two entries give respectively $Z\otimes1$ and $1\otimes Z$ on the degree-two factor. The upper initial symbols at sources $2,6$ and $3,7$ give both exchanges. Take $|00\rangle$ with row $\langle++|$ on this factor, and any vector of nonzero remaining row value. This is legitimate by Lemma 7.3, since both upper conditions fix a one-dimensional row in the factor. Formula (7.4) transports the lower values to the meeting. The normalized value is one, and (4) vanishes in both frames. The sum is $16$.

## 4. Forward values and signs

The preceding sums are strictly positive. By R (7.9), (7.12)–(7.13) the phase is the phase of the initial row ratio for $T'^{-1}$ **times** the scalar of $S$, since $S^{-1}$ occurs in the denominator. The ratios on the two-qubit factor for $T^{-1}$ and $T^{-2}$ are positive on the chosen row and vector.

* For $A,D$ one has $T'=t^{-1}\rho$ and $S=-t^{-3}\gamma$, since $t\gamma^2=1$. The scalar on $D$ is one and the forward phase is $u$. Thus this orientation follows directly with the chosen $T$.
* For $A,P_0$ one has
$$
 T'=t^{-2}\rho^2(1-t\beta/\rho^2),\qquad
 S=t^{-3}\lambda\big(t\lambda-(t\lambda^2)^a\big).
$$
The parenthetic unit on the large side has periodic shift-two symbol. Its trace against $\beta$ on the increment is the negative trace of $\rho^{-2}+\rho^{-1}$. This vanishes modulo $t$, since the trace and second elementary coefficient of $\rho^{-1}$ are integral by the valuation $-1/8$ of each conjugate, and the second Newton sum reduces to the square of the first. The forward phase is $u^2$. On $P_0$ the scalar of $t^{-3}\lambda$ is one. Factoring out $-(t\lambda^2)^a$ leaves a strict increment with trace against $\lambda$ equal to $-\operatorname{tr}\big((t\lambda^2)^{1-a}\big)$, zero in the residue. Thus $S$ contributes $(-1)^a$ and the answer is one.
* For $B,P_0$ one has
$$
 T'=-t^{-1}\beta(1-\rho^2/(t\beta)),\qquad
 S=t^{-2}\lambda^2(1-t\lambda).
$$
The large correction has periodic degree-two symbol and trace against $\beta$ of residue zero since $\rho^2$ has no shift eight. The small correction is again trivial by the trace of $t\lambda^2$. Both scalars are one.
* For $C,D$ one has $T'=t^{-1}\rho$, $S=t^{-3}$. Equation (3) and the positive $T^{-2}$ ratio give one.

Since the $B,C$ models are real, their phases against the self-dual $D,P_0$ are real by the functional equation and the central sign at $-1$. The remaining odd pair Swans are $5$ for $B,D$ and $11$ for $C,P_0$. A quadratic unramified twist therefore makes each remaining sign positive, preserving the signs just computed and the raw center and standard values.

## 5. The other tests

We center the large representation for this paragraph. For the doubled class $B_*$ of root one compare against the product of two $D$'s by R 18.18(iii). Their centers agree and the translation quotient on the quadratic line is unramified. Testing against the trivial line gives ratio one on a quadratic prime, hence the quotient is trivial for all disjoint tests. The functional equation gives $W(\pi\times B_*)=W(\pi\times D)^2$. Similarly scalar-class replacement for tame tests of rank $m$ gives $W^m\omega_Y(t^4)$ by multiplicativity, since the ground residue units are trivial.

For levels $y\ge2/3$ use [Upper §1](Upper.md) with the actual coefficient bounds $v(b_j)\ge-k_j$ in $P_\beta=X^8+\sum b_j X^{8-j}$,
$$
 (k_1,\ldots,k_8)=(0,0,1,1,2,2,3,4).
$$
These follow from (1), also in mixed characteristic. In the proof of (U1) the lower bound can be replaced termwise by any valid bound on $v(b_j)$. Now $(j-1/2)y>k_j$ for every $j$ and $(j-1)y>k_j$ for $j\ge2$, so the trace correction of (U2) vanishes. In the forward unit the shifts are at least $\lceil iy\rceil-i/2\ge1/2$, with equality possible only for $i=1,3$. Their trace against $\beta$ vanishes in the residue, as the leading $\beta^2,\beta^4$ are scaled identities on eight grades. The answer is $W(Y)^8$.

At scalar separation $1/2$ the grids have no shift $1/4$, so the weak and strict groups agree and the graph phase cancels the two linear traces. For the two smaller Swan-one rows of ranks $m=3,4$ take the dualized companion polynomial $X^m-X-t^{-1}$ with center and standard value one. For $B_j$ take $\alpha^2=[c]/t$ with $c\in\mathbf F_4\setminus\mathbf F_2$ and residue character $\xi_j^{-1}$, $\xi_j(c)=\zeta^j$. The graded relations are coprime and the frame traces zero. The two values are therefore the inverse action of $P_\alpha(\beta)$ times the action of $P_\beta(\alpha)$. For Swan one the first polynomial divided by $\beta^m$ is trivial in the character, the only borderline term having trace of $t^{-1}\beta^{-2}$ at $m=3$, zero modulo $t$. In the second polynomial divided by $b_8$ the positive powers have shifts strictly greater than $1/m$ by the improved bounds above. This gives $W^m$.

For $B_j$ the unit $t^4 P_\beta(\alpha)$ has residue $1+c^4=c^2$. In its principal correction the possible trace terms come from odd powers times $\alpha$. The resulting integral scalars over the unramified quadratic extension have even trace on the quadratic line. Thus the small action is $\xi_j(c^2)^{-1}=\zeta^j$. On the large side $t^2 P_\alpha(\beta)$ equals $1+\rho+\rho^2$ through the required shifts. In $B,C$ its value is one. In $A$ divide by $1+\rho$ to obtain $1+\rho^2-\rho^3+\rho^4$ through shift four. The three respective trace residues are $a,1,0$ against $\beta$, and the first symbol is periodic. Thus the large inverse character is $(-u^3)^{-1}=-u$. Restoring the raw center contributes $d^2$ in this column.

Combining these evaluations, with $B_*$ of standard value one and the $B_j$ centered, gives

| raw model | $d$ | $W$ | $D$ | $P_0$ | $B_*$ | $B_j$ |
|---|---:|---:|---:|---:|---:|---:|
| $A_u$ | $u$ | $u^{-1}$ for $a=0$, else $-1$ | $u$ | $1$ | $u^2$ | $-u^{-1}\zeta^j$ |
| $B$ | $1$ | $1$ | $1$ | $1$ | $1$ | $\zeta^j$ |
| $C$ | $1$ | $-1$ | $1$ | $1$ | $1$ | $\zeta^j$ |

The unramified shift multiplier is the shifting scalar to the pair Swan. Thus all the raw choices extend to the centered lifts. The separate arithmetic argument is [Four](../workdirect/Four.md).

## Reproducibility

Run [check_four_split.py](check_four_split.py) with Python 3.10 or later. It uses integer Laurent columns to check (1) by substitution and binary reduction for the indicated relative digits, and enumerates all four weak grade sums including the change of source in $C$. It checks the sign polynomial of $B$ on all $256$ inputs. This verifies the finite calculations. The analytic and representation-theoretic steps above rely on the indicated theorems. The local copy of R used for the equation numbers has SHA-256 69abbf709659bd9c2b81b2a013d65ccb89d4ef07908a757790f0c817aab0f34a.
