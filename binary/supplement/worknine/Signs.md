# The remaining signs over the field of 2-adic numbers

Use the centered octic $X$ of [Mixed](Mixed.md), the same binary label $H=H_X$, $A=A_H$, and the centered sum of probe representations $L_A$ from [Higher](Higher.md). Put
$$
 D=X-L_A-(8-\deg A)\mathbf1,\qquad
 \mathcal R(Y)=W_F(D\otimes Y).
$$
It has virtual dimension zero and determinant one, by the trace of the digits of $A$ and (M7). For $m=\dim Y\le4$ and $y=\operatorname{Sw}(Y)/m>1$, $Y$ irreducible, we prove the following reduction without using the rank-eight correspondence.
$$
 \boxed{\mathcal R(Y)^2=
 \begin{cases}
 H(g_4)^2,&(m,\operatorname{Sw}(Y))=(4,5),\\
 1,&\text{otherwise}.
 \end{cases}} \tag{Q1}
$$
For $y>9/4$ we have $\mathcal R(Y)=1$ by [Deligne–Henniart, Theorem 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22), since $9/8<y/2$. In (Q1) the right side is exactly the square of the desired quotient by [Higher (H1)](Higher.md), since $J_Y(g_4)^2=1$ at $(4,5)$ by the quartic trace calculation. Thus only signs in $1<y\le9/4$ need still be decided by this argument.

## 1. Quadratic products away from the quartic endpoint

Centering $Y$ by an unramified shift does not change $\mathcal R$, since the virtual product has Swan zero. Use finite images. Take $T_n,P_{n,d},T_{n,0},P_{n,d,0}$ and $\xi_a$ as in [Mixed §§2–4](Mixed.md), with $n=2,3$ and $0\ne d\in\mathbf F_{2^n}$. Put
$$
 R_n(a)=W_{T_n}\big(D|_{T_n}\otimes Y|_{T_n}\xi_a\big).
$$
Induction in dimension zero gives
$$
 R_n(a)R_n(a+d)
   =W_P\big(D|_P\otimes (Y\xi_a)|_P\big),\qquad
 R_n(0)=\mathcal R(Y)^n. \tag{Q2}
$$
The second equality uses the unramified induction of one and the zero Swan exponent. Restriction of the virtual class to $P$ corresponds at length two to $D_0|_{P_0}$ with $D_0=X_0-L_{A,0}-(8-\deg A)\mathbf1$. Indeed (M2) preserves $A$, and all probe lines and their unramified factors are tracked by the weak extension in Mixed. The optional unramified sign adjustment of $X_0$ in (M1) is omitted here. It has no effect in the final base-field identity against an induced test because its exponent there is eight times the Swan of the test. We always take the unadjusted transport in local restriction comparisons.

In equal characteristic
$$
 W_{F_0}(D_0 Z)=1\quad\text{for all pure tests of slope at least }4/3
 \text{ in any rank}. \tag{Q3}
$$
Indeed on each irreducible piece the transformed slope is at most four. Strict twisting in [Arithmetic §4](Arithmetic.md) and its formula (3) applied to the probe sum give (Q3). On inducing a test from $P_0$ of slope at least $5/3$ we obtain only such constituents, by restriction, $\Psi_{P_0/F_0}(4/3)=5/3$, and Frobenius reciprocity.

Outside the exceptional quartic $y\ge4/3$. The high slot over $P$ has slope $2y-1\ge5/3$. For $2y-1<2$ transfer both slots and the product at length two. By induction and (Q3) the right side of (Q2) is one. For $2y-1\ge2$ use [Arithmetic §5](Arithmetic.md) over $P$ with low virtual class $D|_P$, whose largest break is $5/4$. That proof of descent needs only a rank-zero class with trivial determinant, breaks below two and phase one for the corresponding product against all slopes at least two. This last input follows by inducing to $F_0$ as above. In either case all distinct pairs in (Q2) have product one. With a third point we get $R_n(0)^2=1$. Taking $n=2,3$ proves (Q1) here.

## 2. Compatibility at the last contact

Let $Y$ have rank four and Swan five. Repeat Mixed §3 including the field of the centered $Y$ in $M$, taking the compositum of just the required fields. The last break over $K$ is now $1+q/4<L$. Section 3 therefore transports the full group to equal characteristic, with $X_0,Y_0$ irreducible of the original ranks and slopes. Over $P$ the last break is exactly $3/2$, where the strict comparison of Mixed §4 stops. We prove that the two transports over $P$ agree on inertia and that the discrepancy acts trivially on the low quotient.

Let $C$ be the final lower group of $M/F$, at index $\ell$. It acts trivially on the fields of the octics and on $K$. It acts faithfully on $Y$. It is central of order two. In fact inertia acts irreducibly on $Y$ by the coprime rank and Swan, and wild inertia centralizes $C$ by the lower commutator bound. The distinct characters of $C$ on $Y$ form a single inertia orbit of odd order dividing four. Hence there is one, so $C$ acts by scalars, and it has exponent two by the last ramification quotient. In particular, writing $\beta$ for the prime of $M$ and $\chi(g)=\overline{g\beta/\beta}$ for an inertia element, we have $\chi(g)^\ell=1$. This follows by conjugating a nontrivial last-group element on the coefficient of $\beta^{1+\ell}$ in its action on the prime. The subgroup over $P$ has the same last lower index and group by intersection.

Retain $D'=qh/2=e(M/P)$ in the notation of Mixed §4 and let $Q_0$ be the matched Eisenstein equation over the maximal unramified part, giving the ordinary length-two transport $N_0/P_0$. Its residue embedding is fixed. As in that section, with $\beta_0$ the prime of the common semilinear transport $M_0$,
$$
 v_{M_0}(Q_0(\beta_0))\ge(5/2)D'.
$$
Here and below extend the valuation to a common algebraic closure. The different formula at the last upper break gives $(5/2)D'-\operatorname{diff}=1+\ell$. A nearest root $\gamma$ therefore has contact at least $1+\ell$ with $\beta_0$. We only claim it lies in an **unramified** extension of $M_0$. To see this put
$$
 B(S)=\beta_0^{-(5/2)D'}Q_0(\beta_0+\beta_0^{1+\ell} S).
$$
In a splitting field every factor other than the nearest has distance valuation from $\beta_0$ equal to its contact with $\gamma$. Indeed the contact is at most $1+\ell$, and the tie case follows by maximality of the nearest valuation. Factor out from each such linear factor the power of $\beta_0$ equal to this contact, and from the chosen one the power $1+\ell$. These contacts are integers since $N_0/P_0$ is Galois. Thus $B$ has integral coefficients. Its reduction is a nonzero constant times the product from the nearest cluster. Its roots there are simple since the distance valuation between distinct roots in that cluster is exactly $1+\ell$. Hensel lifting after a finite residue extension proves the claim. In particular $N_0$ and $M_0$ have the same compositum with the maximal unramified extension of $P_0$, by equality of ramification indices.

For clarity, compare inertia actions in this common extension. Write
$\gamma=\beta_0+c\beta_0^{1+\ell}\bmod\mathfrak p^{2+\ell}$
with a lifted residue coefficient. If $g$ is in inertia over $P$, its two transported prime actions use the same expansion $G$ through degree $1+\ell$, by the length $B_0=\Psi_{M/P}(2)>\ell$ equivariance on each side. The linear coefficient of $G$ has residue $\chi(g)$. On acting on $\gamma$ via $M_0$, the new increment beyond $G(\beta_0)$ has coefficient $c\chi(g)^{1+\ell}$ at degree $1+\ell$. On substituting $\gamma$ in $G$, the corresponding coefficient is $c\chi(g)$. They agree by centrality. These two images of $\gamma$ are roots of the same equation and agree strictly beyond the last contact, hence coincide.

For an arbitrary Weil element over $P$, take both actions on the common compositum with the same lift of the residue action to the residue closure. Use its action on $c$ as well. The same expansion gives agreement through degree $\ell$, without requiring agreement at the next coefficient. Thus the two images of $\gamma$ differ by an element of the last group, since the residue actions agree and the contact is at least $1+\ell$. In particular the actions on $X$, on the probes and on the digit lines coincide. This also gives the determinant and root comparison of Mixed for the octic arising from this enlarged quotient. Applied over $P$, the two transports of the test $Y$ differ at most by an unramified quadratic twist, because the discrepancy is a homomorphism into the central scalar group $C$ trivial on inertia. All these comparisons use the common algebraic closure with the embedding given by $\gamma$.


## 3. Squaring at the quartic endpoint

Define $R_{n,0}(a)$ in equal characteristic with the common transported $X_0,Y_0$ just constructed. The unramified discrepancy in the test over $P$ contributes nothing to (Q2). Indeed the virtual product has rank zero and Swan zero since all lower breaks are strictly less than $3/2$. Its determinant is trivial as well, so the additive characters can be matched freely. Ordinary length-two transfer thus gives
$$
 \frac{R_n(a)}{R_{n,0}(a)}
 \frac{R_n(a+d)}{R_{n,0}(a+d)}=1
 \qquad(d\ne0).
$$
As in §1, taking three points, then degrees two and three, gives
$\mathcal R(Y)^2=W_{F_0}(D_0Y_0)^2$.
The equal-characteristic correction of [Arithmetic (6)](Arithmetic.md) has square $H_{X_0}(g_4)^2$, since the second character factors modulo $u^6$ and $g_4^2=g_8$. Equation (M2) leaves $g_4$ unchanged. This proves (Q1).

## 4. What this reduction loses

A common sign remains invisible to the pair products. In the retained range, for the single binary character $\xi=\xi_1$, the proof gives the further constraint that the discrepancies at $Y$ and $Y\xi$ have product one. For $y\ge4/3$ this is (Q2) in degree one. At the endpoint $J_{Y\xi}(g_4)=J_Y(g_4)^{-1}$ by its definition and $\xi^2=1$. The same equality holds in equal characteristic, so the product of the two predicted corrections on each side is $H(g_4)^2$. The degree-one product comparison therefore suffices here too. Consequently the common sign is constant on the two-element twist orbits. Fixed families are allowed. A sign change on a fixed family is still invisible to this product argument.


## 5. Direct comparison on the fixed families

In fact every fixed family admits a separate comparison. Suppose that $Y\otimes\xi$ lies in the unramified family of $Y$. Thus $Y$ has a self-twist by $\kappa=\xi\nu_z$ with $z^m=1$ by determinants. The order $d$ of $\kappa$ is two or four, and divides $m$. Let $B/F$ be its cyclic extension. The ramification index is two, the residue degree $f=d/2$, and its only positive jump is one. By the eigenspaces of the self-twist intertwiner, $Y=\operatorname{Ind}_{B/F}\alpha$ for an irreducible $\alpha$ of rank $m/d$, of slope $2y-1$.

The field $B$ lies in the field $K$ of Mixed §2. Indeed $\xi$ factors through it and so do the unramified characters of orders dividing four. Over $T_f$ it is either $P_{f,1}$ or its unramified quadratic twist. In the second case a prime is the inverse of a solution of
$$
 v^2-v=-1/2+[a],\qquad a\in\mathbf F_{2^f},\quad \operatorname{Tr}(a)=1.
$$
To verify the field, take $b$ with $b^2-b=a$ in $\mathbf F_{2^{2f}}$ and start at $u_1+[b]$ in the notation of Mixed. The residual error has valuation at least $q/2$ in $K$, the derivative is a unit, and Hensel lifting gives $v=u_1+[b]+O(z_K^{q/2})$ where $z_K$ is the prime of $K$. The action on this pair of roots is the sum of the quadratic character for $u_1$ and the nontrivial unramified quadratic character over $T_f$, by reduction of their differences. Thus this is the required twist. The same construction in equal characteristic is exact. In (M3) adding the matched residue lift and the indicated error preserves precision $3q/4$. Consequently the length-two compatibility proof of Mixed §4 applies to this $B$ as well. The same weak subgroup defines the equal-characteristic correspondent $B_0$. We need only the transport for $X$ and the probes in this step.

If $y\ge4/3$, the descent in §1, now with $\alpha$ itself as high slot over $B$, gives
$$
 \mathcal R(Y)=W_B(D|_B\otimes\alpha)=1
$$
by induction in dimension zero. At $(4,5)$ the order must be two since $f$ divides the Swan. The rank-two $\alpha$ has slope $3/2$ and transfers over $B$ at length two to $\alpha_0$. Put $Z=\operatorname{Ind}_{B_0/F_0}\alpha_0$. This has rank four and pure slope $5/4$ by restriction to the normal subgroup. It is irreducible since every constituent rank must be divisible by four by Swan integrality. Ordinary transfer on the product and induction give
$$
 \mathcal R(Y)=W_{F_0}(D_0 Z)=H(g_4)H_Z(g_4).
$$
Here the possible sign adjustment on $X_0$ has even exponent $8\cdot5$. Apply the same transport and induction to the dimension-zero, determinant-one virtual class $4(\xi-1)$ in place of $D$. This gives $J_Y(g_4)=H_Z(g_4)$ exactly. Thus (H1) holds on the fixed families also at the exceptional endpoint.

## 6. Counting the unresolved twist orbits

Here are the details of the count. Write $M(q,r,j)$ for the number of individual prime-centered classes of rank $r$ and Swan $j$ with residue size $q$. We use this for $r=1,2$ only. Each unramified family of stabilizer order $u$ contributes $r/u$. For a *specified* character of order $d$ as above let $K(q,m,w,d)$ count the centered classes admitting that twist. Set it to zero if $d$ does not divide $m$ or $f=d/2$ does not divide $w$. Otherwise put $r=m/d$. The total number of inducing data with the desired determinant at the ground prime is $2M(q^f,r,w/f-r)$. Indeed the different exponent of the ramified quadratic step is two, so the Swan after induction is $f(\operatorname{Sw}\alpha+r)$. Varying the unramified prime coordinate upstairs by $z$ varies the determinant at the ground prime by $z^{2r}$. Its initial value, including the permutation sign, does not affect the number of choices.

Discard data invariant by the order-two subgroup of the cyclic group. They extend to the unramified intermediate field of degree $f$ in exactly two ways, with rank $r$ and Swan $w/d$. If $d$ does not divide $w$ there are none. Otherwise the determinant condition on these extensions allows two prime values, since the determinant on restriction is squared at the ground prime. The restriction must remain irreducible, which excludes the extensions fixed by the quadratic character of the ramified step. Each of the two prime-value slices has the same size by unramified twisting. Dividing by the two extensions per invariant datum, the number to discard is
$$
 M(q^f,r,w/d)-K(q^f,r,w/d,2).
$$
For $r=1$ the last term vanishes. The recursion at $r=2$ just uses the same calculation for a specified ramified quadratic character, with either unramified part. Divide the number of remaining data by $d$ to obtain $K$ since these data have full orbit. This proves the formula without treating a reducible restriction as an inducing class.

Finally the number of fixed unramified families is
$$
 \frac{2K(2,m,w,2)+2K(2,m,w,4)}{m}.
$$
For even $m$ there are two choices per allowed order and the contribution of each fixed family to the numerator is $(m/u)u=m$, counting the allowable self-twists at every centered lift. For odd $m$ the determinant excludes all fixed families. The exact count in [check_nine.py](check_nine.py) leaves one representative per nonfixed two-element orbit. This is an upper bound on the independent sign comparisons. It does not assert independence between different orbits.


## 7. Removing most slope-two tests

We improve the bound from §6 without using a pair formula in degree eight as an input. In this section write
$$
 r_n(V)=W_{T_n}(D|_{T_n}\otimes V).
$$
For an irreducible $V$ of slope at least $4/3$ this is a sign invariant under twisting by any character of slope at most one. To see the assertion for linear digits, take the weak auxiliary degree in Mixed divisible by $12$ and by $2n,3n$ for all needed $n$ (for example $72$). The proof of §1 gives $r_n(V\xi_a)r_n(V\xi_b)=1$ for distinct digits, also after unramified restriction since purity suffices. For a field with two residues use degrees two and three for the square, then the binary product for the ratio. The argument and the label $A$ are independent of this enlargement, since (M2) recovers the coefficients through four from the same octic factors. Unramified twists cancel directly.

For tame twists use [Deligne–Henniart, Theorem 4.9, p. 111](https://publications.ias.edu/sites/default/files/Number43.pdf#page=23). For two dimension-zero classes with largest breaks $b_1,b_2$ this gives trivial epsilon factor for their product against a pure test of slope $y>b_1+b_2$ when $b_1,b_2\ge0$. Here take $D|_{T_n}$ and $\tau-1$ with $\tau$ tame, using $9/8+0<4/3$. The same theorem gives
$$
 r_n(\eta S)=r_n(\eta)^{\dim S}
$$
for a line $\eta$ of break two and a lower representation $S$ of rank at most four of slopes below one. Indeed the slopes are at most $3/4$ by integrality and $9/8+3/4<2$. Use $S-\dim S$ as the second virtual slot. The assertion extends through slope one by decomposing into unramified digit orbits, removing the linear digit twist by the first paragraph, and using induction in dimension zero and the unramified power law in (Q2).

For a pure test of slope two first take its nonzero top digit orbit of length $n$. Write it as induction from $T_n$ of $\eta S$, where $\eta$ is a line of break two with the digit and $S$ has slopes below two and rank $m/n$. Here is a justification for this use of digits beyond one. On the last group choose a weight and its stabilizer in the Weil group. Wild inertia belongs to the stabilizer by the last-group commutator formula. Over its tame field, of ramification index $e$, the last break is $2e$. Include the conjugates of all break-two digit lines over its unramified part in the common quotient, choosing any extensions of the characters on $U^2/U^3$. This adds no higher break. As in [Smaller §2](../workdirect/Smaller.md), the Frobenius of the stabilizer has at most as many fixed characters on the additive last group as the size of its residue field. The digit lines already supply this number because differences of distinct digits keep break $2e$ under tame restriction. The chosen weight is therefore the restriction of a digit line. It is fixed by inertia and has exactly its residue orbit under Frobenius. Clifford theory gives the asserted decomposition. The same argument works if the weight is first inflated to the enlarged quotient since the last group maps onto the original last group.

For $S$ of slope at most one only the line signs remain. They depend only on the digit, and Frobenius conjugate digits give equal answers. There are $1,1,2,3$ nonzero digit orbits of degrees $1,2,3,4$, hence at most seven signs in total. For higher $S$ there are the following possibilities.

* At $n=1$ the ranks two through four have possible Swans $3$ in rank two, $4,5$ in rank three, and $5,6,7$ in rank four. Translation by the fixed line $\eta$ identifies these unramified families with their slope-two images and respects twisting by $\xi$. The fixed cases are already handled. The nonfixed pairs of §6 give $1+12+68=81$ representatives.
* At $n=2$ the only higher residual case has rank two and Swan three over the residue field of order four. The count is $144$. The four digit twists of break at most one and the three tame characters act on these families. Tame twists with nontrivial residue character cannot fix a family even after a digit twist, by the square of the tame character on determinants. Any nonidentity stabilizer therefore gives a ramified quadratic self-twist up to an unramified sign. The comparison of §5 now applies directly over $T_2$ with the specified digit $b\ne0$. For the twisted quadratic replace $-1/2+[a]$ in that argument by $-[b]/2+[a]$, start from $u_b$, and choose $a$ of trace one. The same precision proof gives the restriction of $D$ over this field and (Q3) after induction all the way to $F_0$. At least $36$ of the $144$ families are fixed by the single digit $1$, by §6 with $q=4,m=2,w=3$. The remaining free orbits therefore number at most $(144-36)/12=9$. There is only one quadratic orbit of leading digits.
* For $n=3,4$ the residual is a line and has integral break below two.

This bounds the entire slope-two group by $7+81+9=97$ signs. The other test slopes contribute at most $177$ by §6. Thus **274 test representatives suffice per octic** for the remaining direct comparison. None of these estimates assumes that every representative is needed.


## 8. Reducing the number of octic rows

The label matching commutes with the twist by $\xi$. Indeed moving it to any probe or the standard test keeps its slope at most one. The comparison there and separation on the split side give $\Pi_{X\xi}=\Pi_X\xi$. For each high test, moving $\xi$ between the two slots now identifies the discrepancies for $X$ and $X\xi$, by the sign invariance in §4.

Exactly $16$ of the $256$ octic families are fixed. The stabilizer is unramified-trivial since eight and nine are coprime. If $X\xi\simeq X\nu_z$, squaring gives $z=\pm1$. The two possibilities are disjoint. In each case the associated ramified quadratic induction has rank-four upper datum of Swan five. Every such datum is regular since an invariant datum would extend to rank four and slope $9/8$, contrary to integrality. The count per character is $2(4\cdot16)/2=64$ prime-centered entries by the same determinant counting as in §6. Dividing the $128$ entries by eight gives the stated number of families.

These fixed octics admit a full independent comparison. If $X=\operatorname{Ind}_{B/F}\alpha$ use the analytic induction of the rank-four partner of $\alpha$. It is supercuspidal by regularity. The mixed projection identity for this **ramified** quadratic extension is [Bushnell–Henniart–Kutzko §§2.5–2.6(c), Appendix A](https://www.numdam.org/item/10.1016/s0012-9593%2898%2980106-7.pdf#page=8). Their hypothesis here is cyclicity in characteristic zero. The argument identifying lower base change in [Induction, characteristic zero](../workdirect/induction.md) works without a change in the order of the ranks for this quadratic extension. In each degree use the actual induction constant $\lambda_{B/F}^{ab}$ and the trace character, rather than its unramified specialization. Both the arithmetic and analytic projection identities carry this same factor, so the comparison in lower ranks cancels it. In particular regularity and the cyclic extension of invariant data, together with lower converse, give restriction compatibility through degree four. Hence the induced partner has the required pair factors by the full lower pair laws. Agreement through level one identifies it with the constructed partner. This step uses no prior compatibility in degree eight.

The remaining bound is therefore $120$ pairs of octic families times at most $274$ test representatives, at most $32,880$ signs. This is a sufficient set of direct identities. We claim no lower bound and do not evaluate the remaining signs here. If the established rank-eight correspondence is used, agreement on the five separating tests identifies every constructed partner with the established one, giving every sign by implication. This last argument is separate from the direct proof.


## 9. Cyclotomic orbits and the last count

We can further reduce the rows using Galois conjugation on the arithmetic side alone. For a finite-image virtual class $U$ of dimension zero, conductor zero and trivial determinant, the exact identity is
$$
 \sigma W(U,\psi)=W(\sigma U,\psi).
$$
Here conductor means the Artin conductor, allowing negative coefficients. To justify the identity, first write $U$ as an integral combination of inductions of differences of a line and the trivial line. Indeed apply Brauer induction to the trivial character and tensor with $U$. On each elementary subgroup this leaves a class of rank zero. Elementary groups are nilpotent, so their irreducibles are monomial. For a permutation term subtract its dimension along a subnormal chain with cyclic prime steps. Each step is a sum of character differences by the cyclic regular representation. Transitivity gives the asserted expression.

Use induction in dimension zero. On each field the ratio of the two line factors is a finite Tate sum times character values, with normalization the inverse square root of the residue size to the conductor difference. This holds also for an unramified line by the unramified twist rule. The product of the normalizing powers is one, since the conductor of an induced difference is the residue degree times the upstairs conductor difference. Thus there is no square-root ambiguity under $\sigma$. Conjugating replaces $\psi$ by a unit multiple, which drops out by the determinant condition. This proves the identity.

Apply it first to $X(P_d-\dim P_d)$ with a prime-one unramified induction of a line digit, as in Arithmetic (4). Its determinant is trivial since the probe determinant is quadratic or trivial and $X$ has dimension eight. Its conductor is zero by unequal slopes. The probe is rational as a representation induced from a sign, and its prime determinant is a sign. Consequently
$$
 H_{\sigma X}=H_X^b,\qquad b\in(\mathbf Z/16)^\times
$$
when $\sigma$ acts with exponent $b$ on the sixteenth roots. Every such exponent occurs. In particular $A$ is unchanged. Apply the same identity to $D\otimes Y$ and, at the exceptional quartic, to $4(\xi-1)\otimes Y$. These meet all three hypotheses. Conjugating a centered probe summand of $L_A$ can introduce an unramified change of prime scalar with its rank-th power one. The product against $Y$ is unchanged since its Swan exponent is that rank times $w$. Thus the discrepancy sign is preserved under simultaneous conjugation of $X,Y$. The test sets are closed under conjugation, so it is enough to prove the full list for one row per orbit.

Twisting the octic by $\xi$ acts on labels by
$$
 H_{X\xi}(f)=H_X\big(f(u/(1+u))\big).
$$
Indeed the twist adds one to every geometric digit. Dividing by the new standard power removes a factor $(1+u)$ per digit, giving precisely the substitution. This also applies when the resulting digit is zero. This involution commutes with all the odd powers. The four probes and primitivity determine its effect. Enumerating these operations in [check_nine.py](check_nine.py), the $240$ nonfixed entries form eight orbits of size two, twelve of size four, six of size eight and eight of size sixteen. There are $34$ rows left.

We also sharpen the free-orbit estimate over the quadratic residue extension in §7. Each of the three nonzero digit twists fixes $36$ of the $144$ families. Any two fixed sets intersect in the common fixed set of all three. In this intersection the unramified signs on the digit self-twists form a homomorphism from the additive group of $\mathbf F_4$ to the two signs, because the unramified stabilizer is trivial. There are four homomorphisms. For a given one, take intertwiners of two independent self-twists and rescale them to involutions. Both have trace zero by conjugation against an element where the corresponding character is negative. Their commutator is scalar by irreducibility. They anticommute, since two commuting traceless involutions in dimension two are proportional, incompatible with distinct twists. After choosing an eigenbasis and a diagonal rescaling we get $\operatorname{diag}(1,-1)$ and the exchange matrix. Conjugation on these two generators determines the entire projective representation, since their common centralizer is scalar. Thus two linear lifts differ by a character. Its break is at most one since the two lifts have slope $3/2$. Modulo unramified twist there are twelve such characters, and the four self-twists identify at least four per family. The common intersection therefore has size at most $4\cdot3=12$. The union has size at least $3\cdot36-2\cdot12=84$. The remaining free orbits number at most five.

Combining the reductions, $34(177+81+7+5)=9,180$ sign comparisons suffice. This bound measures the unproved arithmetic identities in this approach. It gives no evidence that any of the signs are negative.

