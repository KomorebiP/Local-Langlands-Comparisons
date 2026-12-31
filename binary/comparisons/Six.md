# Residual Swan six by interior types and a quartic variation

We use the established local Langlands correspondence (LLC) and identify the proposed split partner by its operational rule. The two external results doing the identification are [Bushnell–Henniart, *To an effective local Langlands correspondence*, §§2.3, 3.6, 6 and 7.6](https://arxiv.org/pdf/1103.5316#page=47) and [Ueda, *Local constructions I*, Theorem 7.7](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=43). We use the 288-page version with SHA-256 69abbf709659bd9c2b81b2a013d65ccb89d4ef07908a757790f0c817aab0f34a. The latter is a local variation formula for disjoint full lines. Its hypotheses concern critical depths and contacts. We do not invoke a correspondence theorem of that preprint at rank eight.

**Statement.** Fix $F$ with residue field $\mathbf F_2$, a prime $t$, additive character of conductor ideal $\mathfrak p_F$ and geometric reciprocity. For an irreducible Weil entry $X$ of rank eight and Swan six choose an unramified twist to determinant one. Use the corrected [unramified induction rule](../supplement/START-EQUAL.md) on the 70 stabilizer-two families, and the operational selection of the [torsion-one models](../supplement/S6-models.md) below on the other 28. The partner is the classical one. In particular the scalar twist of Proposition 8.1 gives the desired all-conductor comparison on these 98 families. The argument presupposes no comparison table for the arithmetic entries. In particular it does not assign the raw monomial names in the historical CSV files by a new proof.

## 1. The 70 unramified inductions

Let $E/F$ be unramified quadratic. By Clifford theory $X=\operatorname{Ind}_{E/F}A$ with $A$ of rank four and Swan three, not inertially equivalent to its conjugate. Rank-four partners are taken in the established convention. Write $\xi$ for the tame restriction of $\det A$. Its principal-unit restriction is trivial by the level, and $\det A(t)=1$ by induction. The representation $A$ is irreducible on wild inertia since its Swan is odd and its rank is a power of two, as in [Scalar §1](Scalar.md). Its endo-class over $E$ has degree four and is totally wild. Call it $\Theta$.

Over $E$ there are $T_4(4,3)=144$ such inertial orbits, in 48 endo-classes with three residue characters each. There are four Frobenius-fixed endo-classes, precisely the lifts of the four binary classes. Indeed a Frobenius-invariant wild class extends to the ground Weil group because the parameter over $E$ has invariant wild restriction and the obstruction to extending the chosen representation across the quadratic quotient can be removed. More explicitly there is a unique inertial extension with trivial tame determinant since fourth powers permute the residue characters. This inertial class is invariant, and a lift agrees with its conjugate up to an unramified sign. Choosing the parameter via the extension of the corresponding irreducible inertia representation to the ground Weil group avoids a possible sign. Over inertia the two extensions differ by a tame character, which is forced to be trivial by determinants. The intertwiner for the ground Frobenius extends the inertia representation since the quotient is infinite cyclic. The ground Swan remains three. Conversely the four distinct ground classes stay distinct because the inertia group is unchanged. Of the fixed classes, precisely the nontrivial residue characters give the four regular orbits. The other $(48-4)3/2=66$ are full.

For a nonfixed $\Theta$ the tame parameter field downstairs is $E$, by the ramification theorem and its tame-lift compatibility (BH §§6.1–6.2). The endo-class is uniquely determined by the interior class. Choose the realization of [S6p-upper-two §1](../supplement/S6p-upper-two.md), identifying the embedding of $E$ by $\Theta$. To put the Weil datum in the normalized form of BH §7.6, let $\chi$ be the tame character with $\chi^4=\xi$ on residue units, extended trivially on $t$. Take $\rho=A\chi^{-1}$ and $\tau=\chi$. The ambiguity in the Types Theorem is unramified since $e(E/F)=1$. In BH §3.6 the tame type is transported to the parameter field $P$ by the norm $N_{P/E}$. On Teichmüller units this raises the character to the fourth power, so the transported character is precisely $\xi$.

The canonical extension $\nu$ of BH §7.6 has equal traces at the two generators of the residue group $\mu_3$ since both are $E/F$-regular. Its determinant on that group is therefore trivial. Indeed the multiplicities of the two primitive eigenvalues agree. Conversely det-one normalization of a given implementation is unique since the Heisenberg dimension is a power of two. Thus in dimension one the actual residue character is $\xi$. In dimension two the character $\xi$ is the scalar **twist** of the determinant-one implementation, as prescribed in [S6q-nonbinary §2](../supplement/S6q-nonbinary.md). In the latter case the nontrivial permutation of the three nonzero Heisenberg symbols makes the action nonscalar and its untwisted trace is $-1$.

For fixed $\Theta$ the tame parameter field is $F$ and the multiplicity is two. The interior simple character descends as above, and $\mathrm{GL}_2(\mathbf F_2)$ has just one cuspidal representation, the sign. This gives the repeated prescription. In all 70 cases we have now fixed the inertial class. The four centered lifts give distinct standard roots because the action of $\mu_8$ on the root is by $z^6$, with kernel precisely $\mu_2$. Matching the actual $W=W(X)$ therefore selects the classical partner. No equal-level integral is needed for this conclusion.

## 2. The 28 full totally ramified lines

Write $P_Y$ for the pair root against an ordinary quartic test $Y$ of Swan three. The conductor formula [Bushnell–Henniart §5.4](https://arxiv.org/pdf/1510.01528#page=24) gives pair Swan $18+8d$, where $d$ is the distance from the endo-class of the **dual** quartic. Indeed the quartic is minimal of level $3/4$ with structure function $9/16+d/4$ up to that level. There are two groups of two such quartics, at mutual distance $1/2$ between groups and $1/4$ within a group. On a complete quartic chain this follows directly from their two possible second symbols $a$ and two extensions at the first unit for each symbol, as in [S6-top-matrix §2](../supplement/S6-top-matrix.md). Use the order $(R_0,R_1)$ for $a=0$ and $(C_+,C_-)$ for $a=1$, with the lifts of [S6r-five §2](../supplement/S6r-five.md).

Here are the full simple parameters in companion form. We use eighths for the shift, write $B$ for the octic companion, $\theta$ for its full simple character, $x=tB$, $I=W^4$, and set $Z=X^4-a t^{-2}X-t^{-3}$. In polynomial formulas only, $X$ denotes the polynomial variable.
$$
\begin{array}{c|l|l|l}
 r & P_B(X) & \text{choices} & \text{sorted pair Swans}\\ \hline
 1 & Z^2-t^{-4}X & \text{one per predecessor} &19,20,22,22\\
 3 & Z^2-bt^{-1}X^2 Z-t^{-3}X^3 & a,b,\text{two extensions}&21,21,22,22\\
 5 & (X^4-t^{-3})^2-t^{-5}X(1+b(t^3X^4-1)+ctX)
        & b,c,\text{four extensions}&23,23,23,23
\end{array}
$$
The letters $a,b,c$ are bits. The three polynomials are those of [S6r-one §1](../supplement/S6r-one.md), [S6r-three §2](../supplement/S6r-three.md) and [S6r-five §2](../supplement/S6r-five.md). For $r=5$ take predecessor $a=0$. To verify these are full lines use Ueda Proposition 6.8 and Lemma 6.9 at the cut $r/8$. The quartic predecessor has critical depth $6/8$. In the two-block frame $f_0+Z f_1$ use offsets $0,-18-r$. The initial relation for $Z^2$ has a nonzero right hand side of degree $-2(18+r)$ from the indicated constant term in $Z$. The linear coefficient in $Z$ contributes strictly higher degree. The value group of the predecessor has only even grades, while $18+r$ is odd. Hence the initial relation gives a graded field. This proves fullness and the claimed critical depth. Transfer the predecessor and perturb by the coefficient difference on the strict group as in (6.9). The choices on principal field units differ by the characters modulo depth $(r+1)/2$, giving $1,2,4$ choices. At $r=1$ take each predecessor separately. At $r=3,5$ fix the first dual test in the indicated quartic group as predecessor. Contact with that predecessor is exactly $r/8$ by the different initial relations at that cut, giving the listed conductors by the ultrametric. The tests below verify that all 28 choices are distinct, exhausting the count $T_2(8,6)=32-4=28$.

At $r=1$ take the unique nearest dual quartic as predecessor. In each row of this table the standard root leaves two lifts of a fixed inertial class, exchanged by the sign twist. Any one odd column separates them. We always use an actual odd pair root for this last choice. Thus the task left is to identify the inertial class.

## 3. One variation identity for both other indices

Let $a$ specify the nearest group at $r=3$, and take $a=0$ at $r=5$. Use the two dual quartic tests $D_e$ with companion polynomials
$$
              P_e(X)=Z-e t^{-1} X^2,\qquad e=0,1.
$$
Write $Y_e$ for the corresponding ordinary tests. They are $R_0,R_1$ or $C_+,C_-$ in that order. Take the character of $D_0$ of value $s=1$ or $-i$, respectively, on $1+tD_0$. The latter value is $W(C_+)^4$ by the quartic standard root computation. Choose $D_1$ by the strict perturbation (6.9). In the quartic powers frame $D_1-D_0=t^{-1}e_2\lambda$ where $\lambda$ extracts the last coefficient. This has shift $-2$ in eighths. Its trace pairing with $tD_0$ is one and with all increments of degree at least four is invisible. Hence it changes the character at $1+tD_0$, giving the other member of the pair. Replacing the argument by $1+tD_1$ changes the value back by the strict character, since $t(D_1-D_0)$ has degree six and the same residual trace pairing. For $y_e=tD_e$ the quartic field character $\Lambda_e$ therefore has
$$
               \Lambda_e(1+y_e)=s,\qquad \Lambda_e(y_e)=W(Y_e).
$$
The latter follows by the odd-index standard integral, zero trace, trivial center and duality. The quartic labels are exactly the convention of S6r-five (3). For $a=0$ the two quartic characters are trivial on $1+y_e^2$ and $1+y_e^3$ by the strict trace.

Apply **Theorem 7.7 of Ueda I with the two quartics as varying first rows** and the rank-eight candidate as fixed column. The perturbation depth $1/4$ is strictly below their critical depths $3/4$ and below the two relevant contacts $3/8,5/8$. The rows are aligned in the same powers order by the construction just given and Lemma 6.9. The lines are full, disjoint from the fixed column, with finite-order centers. The quartic traces vanish. In (7.16) the row translation scalar is the quotient of the one-dimensional extended type values by Lemma 7.6. The gamma factors used there have dualized second slot, so they are the duals of our ordinary pairs. Thus at the center their ratio is the inverse of the ordinary ratio by trivial centers. We obtain
$$
 \boxed{\displaystyle\frac{P_{Y_1}}{P_{Y_0}}=
 \frac{\Lambda_1(P_B(D_1))}{\Lambda_0(P_B(D_0))}
 \theta\!\left(\frac{P_1(B)}{P_0(B)}\right)^{-1}.}                    \tag{1}
$$
This step uses a stated result on varying simple characters, avoiding an extrapolation of a rank-bounded comparison or an evaluation of the absolute rank-eight Jacquet integral.

## 4. Index three

Put $d=t^3B^4-1-a x$ and $h=d/x$. Then $d^2=x^3+b x^2d$, $h^2=x(1+b h)$ and $h$ is a field prime. Write $L=\theta(1+h)$. The value of $a$ is already known by the nearest pair. For $b$ use the actual normalized break-one line factor $U_1$.

Here is the line calculation independently of a Rankin–Selberg integral. The argument of [Scalar §2](Scalar.md) at $l=8$ works since the octic action on $1+\mathfrak P^4$ is scalar and the pivot $t^{-1}(1+x)$ acts by a scalar even on a higher-dimensional inducing space. For the centered break-one line $\chi$ this gives
$$
 U_1=W(X\otimes\chi)/W(\chi)^8
       =\psi(\operatorname{tr} B)\theta(1+x)^{-1}\chi(\det(1+x))^{-1}
       =(-1)^{a+b}.
$$
Indeed $P_B$ has zero subleading coefficient and $t^8P_B(-t^{-1})\equiv 1+bt\bmod t^2$. For the unit value put $B=\gamma+E$ with $\gamma$ the repeated quartic predecessor and $E$ of shift at least $-3$. On $1+t\gamma$ the transferred value is $s^2=(-1)^a$, times the perturbation sign $\psi(\operatorname{tr}(Et\gamma))$. Replacing $t\gamma$ by $x$ adds the strict sign $\psi(\operatorname{tr}(BtE))$ because $tE$ has degree at least five. The two signs cancel since $tE^2$ has positive shift.

For (1) the translations are
$$
 t^6P_B(D_e)=-y_e^3(1-e(1-b)y_e),\qquad
 \frac{P_1(B)}{P_0(B)}=1-\frac{x^2}{d}=1-\frac h{1+b h}.
$$
Negating an increment of positive degree has no effect at the relevant characters because the shift of $2$ is at least eight. The second expression therefore has value $L^{1-2b}$. This proves precisely the identifying ratio of [S6r-three (1)](../supplement/S6r-three.md)
$$
       \frac{P_{Y_1}}{P_{Y_0}}=
       \left(\frac{W(Y_1)}{W(Y_0)}\right)^3 s^{1-b} L^{2b-1}.
$$
Now $2b-1$ is $1$ or $-1$, so the ratio reads $L$ itself. For each $a,b$ the two extensions differ at the field prime digit $1+h$. This identifies all eight inertial classes.

## 5. Index five

Let $\rho=t^3B^4-1$. Then $\rho$ is a field prime and $\rho^2=x(1+b\rho+cx)$. First,
$$
                 I=W^4=\theta(1+\rho)^{-1},\qquad I^4=(-1)^b.          \tag{2}
$$
We recall the short half-cut argument to specify the first equality. At index six the strict group contains $1+\mathfrak P^4$ and the weak group contains $1+\mathfrak P^3$. For a degree-three mask $u$ on the eight binary grades take a lift $V_u$ and set
$$
 A(u)=\psi(-\operatorname{tr} BV_u)\Lambda(1+V_u).
$$
It is independent of the lift. Products have cocycle $(-1)^{\sum_i u_{i+3}v_i}$ from their degree-six cross term. Masks constant on each parity act trivially after normalization. Indeed they lift to off-diagonal quartic centralizer shears on the two predecessor blocks. The transferred character there uses the quartic determinant. Its third digit has trivial value, and the perturbation is the removed trace. This also shows that the field character at any increment of degree at least three is the trace sign, since the initial mask of a field element of degree three is constant. The mask pairing between the two parity supports is perfect modulo their constant masks. The weak quotient has $2^6$ elements since the critical cut five gives the same strict and weak half groups as the repeated quartic at shifts above $5/2$ and at least $5/2$, respectively. Within the degree-three quotient only the two parity constants are strict. Thus the eight-dimensional Heisenberg representation has a unique line fixed by one parity subgroup.

The element $B$ acts by an even rotation on masks and preserves the chosen line. In the standard integral take a unit vector there and the inverse strict trace on $1+\mathfrak P^4$. Dual support is $B(1+\mathfrak P^3)$. The remaining sum of the expectations of $A(u)^{-1}$ is positive. Split the masks into even and odd supports with the odd subgroup fixing the vector. Only constant even components contribute, by the pairing. The zero even part contributes 16 and the full even part contributes the sum of the parity sign over all odd masks, zero. Since $\operatorname{tr} B=0$, $W$ is the eigenvalue of $\Lambda(B^{-1})$ on the fixed line. Raising to the fourth power and using the center gives the first equality of (2).

For explicit verification the traces $\overline{\operatorname{tr}(B\rho^j)}$ at $j=3,4,5,6$ are $(b+c,b,1,0)$. One way to reproduce them is to use the characteristic polynomial of $x$,
$$
  X^8-bt X^5-2t X^4-ct^2X^2+(b-1)t^2 X+t^2 .
$$
Take its power sums $p_m$ by Newton recursion. The required residue at $j$ is
$$
 \sum_{i=0}^j(-1)^{j-i}{j\choose i}\,
                         \overline{p_{4i+1}/t^{i+1}}.
$$
The terms are integral by the valuation $1/4$ of $x$. Equivalently the seven residues $\overline{p_{4i+1}/t^{i+1}}$ at $0\le i\le6$ can be obtained by multiplying the logarithmic derivative of the reciprocal polynomial by $-X$ and retaining those indices. In particular (2) follows by evaluating $(1+\rho)^4$ at the fourth digit. At fixed $b,c$ the four choices of $\theta$ differ by the four characters of the cyclic group $U_K^1/U_K^3$ generated by $1+\rho$, where $K=F[B]$. Hence $I$ distinguishes the four extensions and recovers $b$.

For the last bit use (1) on the two towers $R_0,R_1$. Here
$$
 t^6 P_B(D_e)=-y_e(1+be y_e^2+cy_e-e y_e^3).
$$
Their translation ratio is one since both standard roots are one and all the indicated principal units have value one. On the octic,
$$
 \frac{P_1(B)}{P_0(B)}=1-\frac{x^2}{\rho},\qquad
             \frac{x^2}{\rho}\equiv \rho^3+b\rho^5\pmod{\rho^7}.
$$
The trace residues just calculated give $b+c+b=c$. This proves $P_{R_1}/P_{R_0}=(-1)^c$ as in [S6r-five (1)](../supplement/S6r-five.md). All 16 inertial classes are distinguished.

In each case the observations were calculated on actual split candidates. The established correspondence supplies a partner having exactly the observations read on the arithmetic side, so injectivity and exhaustion force the prescribed one. The chosen standard value and the remaining odd pivot then give the same individual lift. This is an identification argument for all pair factors via LLC. It does not infer absolute pivot phases from relative phases.

