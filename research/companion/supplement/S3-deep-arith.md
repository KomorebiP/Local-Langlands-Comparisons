# Higher-depth arithmetic tests at binary rank eight and Swan three

Research calculation for independent review · 30 December 2026

I compare a determinant-one rank-eight Weil representation $X$ of Swan three with the rank-two Swan-one test $D$ and the rank-four Swan-two tests $B_*,B_i,P$ of [Fifty-seven](Fifty-seven.md). Work first in $F=\mathbf F_2((t))$ with the constant-coefficient sign and its trace pullbacks. All breaks of the final inputs and tensors are below one. Thus the conclusions transfer to any field with two residue elements by [Dyadic §4](Dyadic.md). Only the finished representations and factors are transferred. The calculations in larger auxiliary fields are made in equal characteristic.

Write $W$ for the central epsilon value. The tests $A$ have break $1/2$ and the large row has break $3/8$, so the pair Euler factor is one and the pair exponent with this additive character is $8\operatorname{Sw}(A)$. In particular the ordinary conductors are $24$ and $48$ respectively. I calculate the unramified-twist invariant quotient on normalized rows
$$
 R(X,A)=W(X\otimes A)/W(A)^8 .
$$
Twisting $A$ by an unramified character never changes this ratio. On $X$ a determinant-preserving unramified twist does not change it. The determinant-one condition also makes the quotient independent of a change of additive character.

The cases here are the symplectic lifts of $X$, and the following two inertial classes with their normalized lifts. Take
$$
 u^8=t(1+u),\qquad L_0=F(u),\qquad
 X=(\operatorname{Ind}_{L_0/F}\lambda)\nu_z,\qquad
 \lambda(u)=1,\quad \lambda(1+u)=\epsilon i,\quad z^8=\epsilon i
$$
where $\epsilon=\pm1$, $\lambda$ has conductor three, and $\nu_z(t)=z$. The permutation determinant is trivial by [Eight-arithmetic §1](Eight-arithmetic.md), giving the indicated normalization. The argument below does not depend on the exhaustion of this list.

| $X$ up to normalized unramified twist | $D$ | $B_*$ | $B_i$ for each $i$ | $P$ |
|---|---:|---:|---:|---:|
| Symplectic | $1$ | $1$ | $1$ | $1$ |
| Either induction above | $-1$ | $1$ | $-1$ | $1$ |

## 1. Reduction for $D,B_*,B_i$

Let $E=k((t))$ with $k=\mathbf F_{2^f}$, $f=1,2$. Put $\Psi(x)=(-1)^{\operatorname{Tr}_{k/\mathbf F_2}x}$. Over $E$ take the symplectic quaternion entry $D_a$ in variable $t/a$ where $a\in k^\times$, as in [Dyadic §2](Dyadic.md). At $f=1$ this is $D$ up to unramified twist. At $f=2$ induce a tame twist of $D_a$ to get the torsion-two rows. Here $a=1$ gives $B_*$, and $a\ne1$ gives $B_i$. By unramified induction in virtual dimension zero it suffices to calculate
$$
 R_E=\frac{W_E(X|_E\otimes D_a)}{W_E(D_a)^8}.
$$
Indeed an extra tame twist in this quotient has no effect. I use [Deligne–Henniart 4.2](https://publications.ias.edu/sites/default/files/Number43.pdf#page=20), abbreviated DH, applied to $X|_E-8$ against any such twist of $D_a$. The quotient has two-power order, since the rank and the virtual determinant cancel. Varying the tame twist by an odd-order residue character multiplies the quotient by an odd-order root of unity by [DH 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) on each factor. Unramified shifts cancel by the conductor. For symplectic $X$ the numerator is orthogonal of determinant one and has root one by [Deligne (1.4)–(1.5)](https://publications.ias.edu/sites/default/files/Number26.pdf#page=3) in characteristic two. The denominator is one by symplectic duality.

Now take the monomial $X$. Put $L=E(u)$ and $\lambda_L=\lambda\circ N_{L/L_0}$. Write $\Delta=(\epsilon i)^f$. The restriction of $\nu_z$ to $E$ has eighth power $\Delta$ at $t$. The permutation representation of $L/E$ has determinant one and largest break $1/7<1/4$, by Eight-arithmetic §1. Apply DH 4.6 and cancel the induction constants for the difference of representations of the same dimension. This gives
$$
 R_E=\Delta\frac{W_L(V\lambda_L)}{W_L(V)},\qquad V=D_a|_L.
$$
The common break of $V,V\lambda_L$ is $8/2-1=3$ by the upper subgroup formula, since $\lambda_L$ has break two.

Let $d=a^2$, so $d^8=a$ and $d^3=1$. Put $u=dv^3$, $K=k((v))$, and $h=v^8(1+dv^3)^{-1/3}$, so $t=a h^3$. Passing to the tame cubic $K/L$ **cubes** the preceding ratio of roots. Indeed by induction and DH 4.6 the correction involves the determinant of the tame permutation representation, which is unramified because inertia acts by three-cycles. Its value depends only on the conductor exponent, identical for the two entries. The induction constants cancel.

## 2. A quadratic induction and its linearizing coefficient

Over $k((h))$ the tower for $D_a$ is
$$
 y^4+y=h^{-1},\qquad Z^2+Z=y^3.
$$
Take $c\in\mathbf F_4$ of trace one over $\mathbf F_2$ when $f=1$, and $c=0$ when $f=2$. Write $\delta=c^2+c$ and put $b=y^2+y+c$, $w=1/b$. Then
$$
 b^2+b=h^{-1}+\delta,\qquad h=w^2/(1+w+\delta w^2),\qquad B=k((w)).
$$
The restriction of $D_a$ to $k((h))$ is induced from a line $\rho$ over $B$. For $f=1$ this is the cyclic subgroup calculation in [Quaternion §1](inputs/Quaternion.md) with an unramified twist. Concretely the lifts of translations by $\mathbf F_2$ on $y$ form a cyclic group of order four with two distinct eigenlines. Frobenius composed with translation by $c$ fixes $b$ and commutes with this cyclic group, since the Frobenius change of the central digit on the lift of $1$ is cancelled by $\operatorname{Tr}_{4/2}c=1$. For $f=2$ Frobenius already commutes with it. The stabilizer of a line has index two. The square of the line on inertia is the quadratic Artin–Schreier character of $b+c$ after adjoining the constants, as witnessed by $y^2+y=b+c$. It follows that $\rho(1+Yw^2)=\Psi(Y)$ for $Y\in k$, by squaring $1+\sqrt Y w$ and the simple-pole rule, with unramified norm and trace if needed. Its break is two by the quadratic extension of break one and the break $3/2$ over $k((h))$. Thus $\rho$ is linearized on $w^2O_B$ by $w^{-3}$, since the additive character there reads the residue against $\mathrm dh/h=\mathrm dw/(1+w+\delta w^2)$. I use the equal-characteristic trace-residue identity as in [Eight-arithmetic §6](Eight-arithmetic.md).

Let $M=BK=K(b)$ and
$$
 x=b+v^{-4}+v^{-2}+v^{-1},\qquad \pi=v^3 x.
$$
Then $x^2+x=dv^{-5}+O(v^{-2})$, so $M/K$ is quadratic of break five, $\pi$ is a uniformizer, and
$$
 \pi^2+v^3\pi=dv+O(v^4),\qquad v=d^{-1}\pi^2(1+O(\pi^5)).
$$
Here the first error is a power series in $v$. In particular $[M:B]=8$, since $[K:k((h))]=8$, and the quadratic induction restricts to the single induction of $\rho_M=\rho\circ N_{M/B}$. The additive character on $M$ reads $\Psi$ of the residue against $\mathrm dh/h$. Differentiating the last equation gives $\mathrm dv/\mathrm d\pi$ with initial term $v^3/d$, and $\mathrm dh/h=d\,v^2\,\mathrm dv/(1+dv^3)$. Thus $\mathrm dh/h$ starts with $v^5\mathrm d\pi$ and has valuation ten. Consequently the conductor ideal is $\pi^{-10}O_M$, and the different exponent over $B$ is ten. Put $C=w^{-3}$. It has valuation $-24$ and
$$
 \psi_M(C\pi^{13}Z_1)=\Psi(d\overline Z_1)\quad(Z_1\in O_M)
$$
since $w\sim v^4$, $v\sim d^{-1}\pi^2$ and $d^7=d$.

I claim
$$
 \rho_M(1+Z)=\psi_M(CZ)
 \quad\text{for }v_M(Z)\ge7,\quad\text{and also for } Z=X_0\pi^6,\ X_0\in k.
 \tag{1}
$$
The trace of every such $Z$ has $B$-valuation at least $\lfloor(6+10)/8\rfloor=2$. In the expansion of the norm all terms of degree three or greater have valuation at least $\lceil18/8\rceil=3$. It remains to show that the second elementary symmetric sum $e_2(Z)$ has valuation at least three. I use
$$
 e_2(p+q)=e_2(p)+e_2(q)+\operatorname{Tr}(p)\operatorname{Tr}(q)+\operatorname{Tr}(pq)
$$
over $B$. The eight conjugates of $u$ come from $U^8+tU+t$, so the first six elementary symmetric sums vanish. In particular $e_2(u^j)=0$ for $j=1,2,6$ by symmetric homogeneity up to weight six, and squaring for $j=6$. The traces of $u,u^2,u^6,u^8$ are zero.

For $Z=X_0\pi^6$, use $\pi^6=d^{-1}u+O(\pi^{11})$ and the trace bound. For $v_M(Z)\ge7$ use
$$
 Z_0=(u^2/w)(u^4/w^3+d).
$$
It has valuation seven because $w^{-1}=v^{-4}(1+v\pi+v^2+v^3)$, so the second factor has valuation three. The preceding identities give $e_2(Z_0)=\operatorname{Tr}(Z_0)=0$. Write $Z$ as a $k$-linear combination of $Z_0,w$ modulo $\pi^9$. The second sum vanishes on that combination. The cross trace with the error has valuation at least $\lfloor(16+10)/8\rfloor=3$, and the second sum on the error has valuation at least $\lceil18/8\rceil$. This proves (1) by the linearization over $B$. It also proves that the break of $\rho_M$ is thirteen.

## 3. The two-digit sum

Put $\lambda_M=\lambda_L\circ N_{M/L}$. Its break is seven by the tame cubic and the quadratic of break five. For $X_0,Y_0\in k$,
$$
 \lambda_M(1+X_0\pi^6+Y_0\pi^7)=\Psi((X_0^2+Y_0)/d^2).
$$
Indeed in the quadratic norm, $\operatorname{Tr}\pi^6\equiv0$, $\operatorname{Tr}\pi^7\equiv d^3v^6$ and $(N\pi)^6\equiv d^6v^6$ modulo $v^7$, by the quadratic recurrence. The resulting digit at $v^6=u^2/d^2$ passes through the tame cubic norm with coefficient three, hence one in $k$. The last digit of $\lambda_L$ is the absolute trace sign by unramified norm. Moreover
$$
 N_{M/L}(w^3)=\frac{(t/a)^3}{(1+\delta^3t/a)^3},\qquad
 \lambda_M(C^{-1})=\Delta.
$$
The norm identity follows by taking the quadratic norm $h/(1+\delta h)$ of $w$ and cycling the three conjugates of $h$ over $L$. Use $t=u^8/(1+u)$ and $(1+u)^{-3}\equiv1+u\bmod u^3$.

By induction the ratio over $K$ is $W_M(\rho_M\lambda_M)/W_M(\rho_M)$. Both Tate sums have conductor fourteen and use arguments $C$ times units. Averaging by $1+\pi^8 O_M$ using (1) forces the unit to be $1$ modulo $\pi^6$. The remaining digits are $1+X_0\pi^6+Y_0\pi^7$ modulo $\pi^8$. Relative to the value at one the common summand is $\Psi(dX_0Y_0)$, by factoring the two digits and using (1) with the correction in degree thirteen. All higher terms are invisible. Thus
$$
 R_E^3=\Delta^3\Delta
 \frac{\sum_{X_0,Y_0\in k}\Psi(dX_0Y_0+(X_0^2+Y_0)/d^2)}
      {\sum_{X_0,Y_0\in k}\Psi(dX_0Y_0)}
 =\Psi(d).
$$
In fact the sum in $Y_0$ forces $X_0=d^{-3}=1$ above and $X_0=0$ below. Since $R_E$ has two-power order, $R_E=\Psi(d)=\Psi(a)$. This gives $-1$ over $\mathbf F_2$ and over $\mathbf F_4$ gives $+1$ precisely for $a=1$, proving the first three columns.

## 4. A half-integral endpoint lemma for a scalar test

Here is an arithmetic lemma used for the last column. Let $M$ have characteristic two. Suppose $V$ is a finite-image Weil representation of dimension $d$ divisible by four, of determinant one, entirely of break $b=l/2$ with $l$ a positive odd integer. Assume that the group at $b$ acts through a single nontrivial scalar character. Let $\rho$ be a character of break $l$. I obtain
$$
 W_M(V\rho)=W_M(\rho)^d.
 \tag{2}
$$
The equality $l=2b$ is outside the direct strict hypothesis of DH 4.6. The dimension hypothesis in this lemma removes a quadratic norm correction.

Take the additive character of conductor ideal $\mathfrak p_M$ inducing the absolute trace sign $\Psi_M$ on the residue field $k_M$. The original quotient is independent of that choice. Take a linearizing coefficient $c$ of valuation $-l$ for $\rho$ on units $1+x$ with $v_M(x)>l/2$.

**Brauer decomposition.** Work in the finite group cut out by $V$. Its last ramification subgroup $J$ is central by the scalar hypothesis. By [DH 2.2 and the central case of its proof](https://publications.ias.edu/sites/default/files/Number43.pdf#page=13), write $V$ as an integral virtual sum of inductions of lines $\xi$ from extensions $N/M$ whose subgroups contain $J$, with the same character on $J$ in every term. For one such term let $e,f,d_N$ be the ramification degree, residue degree and different exponent of $N/M$, and $\delta=d_N+1-e$. The last break of the permutation representation is strictly below $b$. By [DH 3.2–3.3](https://publications.ias.edu/sites/default/files/Number43.pdf#page=14) the breaks of $\xi$ and $\rho_N=\rho\circ N_{N/M}$ are respectively
$$
 b_N=eb-\delta,\qquad l_N=el-\delta .
$$
In particular $e$ is even by integrality of $b_N$. Thus $\delta>0$. Put $q=eb=el/2$. The additive character $\psi_N=\psi_M\circ\operatorname{Tr}_{N/M}$ has conductor ideal $\mathfrak p_N^{1-\delta}$. We have $b_N=q-\delta>0$ and $l_N=q+b_N$.

**A common last digit.** Choose $\alpha_N$ with
$$
 \xi(1+x)=\psi_N(\alpha_N x)\quad(v_N(x)\ge b_N),\qquad
 v_N(\alpha_N)=-q.
$$
The residue $a=\overline{\alpha_N^2/c}$ is the same in the algebraic residue field for every term and belongs to $k_M$. Indeed pass to the compositum of any two of the fields $N$ inside the given finite Galois extension, including any conjugate fields. Its subgroup still contains $J$. In the step from either $N$ to the compositum the last relative permutation break is strictly below $b_N$. The norm on the top digit is the trace by [DH (3.4.1), Proposition 3.8 and Corollary 3.12(i)](https://publications.ias.edu/sites/default/files/Number43.pdf#page=19). The same $\alpha_N$ therefore expresses the pulled-back last character with respect to the pulled-back additive character. Both lines on this common last group give the same character of $J$. By reciprocity and additive duality their coefficients coincide to leading order. Squaring and dividing by $c$ gives the same residue. The same comparison with all conjugates shows this residue is fixed over $k_M$.

**Quadratic contribution.** For $v_N(x)\ge q$ the second elementary symmetric sum in the norm can contribute at degree $l$, whereas all higher sums have valuation $>l$. For each residue embedding of $N$ the $e$ conjugates of $x$ have identical leading terms at this degree in the following sense. For $v_N(x)=q$, the square of each conjugate divided by a ground prime to the power $l$ has the same residue for that embedding, so the leading terms agree by injectivity of squaring. Pairs from two different residue embeddings occur with the even multiplicity $e^2$. Pairs in one embedding have multiplicity $\binom e2\equiv e/2\bmod 2$. The trace term has valuation strictly greater than $l/2$ by integrality. It follows that
$$
 \rho_N(1+x)=\psi_N(cx)\,
 \Psi_N\big(\overline{c x^2}\big)^{e/2}
 \qquad(v_N(x)\ge q),
 \tag{3}
$$
where $\Psi_N$ is the absolute trace sign on $k_N$.

Represent the second factor by $\psi_N(Ax)$ on this ideal, with $v_N(A)\ge-\delta-q$. Then $v_N(A/c)\ge b_N$. Averaging the Tate sums for $\rho_N$ and $\rho_N\xi$ over $1+\mathfrak p_N^q$ forces their arguments to lie in
$$
 (c+A)(1+\mathfrak p_N^{b_N+1})
$$
since $q>b_N$ and $q+b_N=l_N$. On this coset the inverse character of $\xi$ is constant, so
$$
 \frac{W_N(\rho_N\xi)}{W_N(\rho_N)}
 =\xi(c^{-1})\,\Psi_N(a)^{e/2}.
$$
Indeed $\xi(1+A/c)=\psi_N(\alpha_N A/c)$, and (3) evaluates the latter factor by putting $x=\alpha_N/c$, of valuation $q$.

**Descent.** For the permutation representation of $N/M$ use DH 4.6–4.7, since all its breaks are strictly below $b$. This contributes its determinant at $c^{-1}$ to the quotient by $W_M(\rho)^{ef}$. The change from the permutation representation to the induction of $\xi$ contributes the preceding ratio by induction in virtual dimension zero. The determinants combine by the induction determinant formula. The remaining factor is $\Psi_M(a)^{ef/2}$. Taking the virtual product gives $\det V(c^{-1})\Psi_M(a)^{d/2}=1$, proving (2).

## 5. The rank-four test with no nonidentity unramified self-twist

Use the natural tensor induction $P_0$ of [R4-arithmetic §2](R4-arithmetic.md), since unramified normalization of the test is irrelevant. Pass to $K=\mathbf F_8((s))$ with $s^3=t$. Its degree over $F$ is nine. If $R_K$ is the same quotient for $X,P_0$ restricted to $K$, then $R_K=R(X,P_0)^9$. Indeed the tame permutation correction from DH 4.6 is evaluation of its determinant, an unramified character or a tame quadratic character, on the two twisting elements with multiplicities. Here the determinant is unramified since inertia acts through order three. Its contribution cancels by the pair conductor. Induction factors cancel in dimension zero. By DH 4.2 the original quotient has two-power order. It is enough to prove $R_K=1$.

Choose $\zeta\in\mathbf F_{64}^\times$ of order nine with $\zeta^3$ equal to the nonidentity cubic label for $P_0$. After enlarging constants the two quaternion towers of $P_0$ are
$$
 y_1^4+y_1=\zeta/s,\qquad y_2^4+y_2=\zeta^{-1}/s,\qquad
 Z_i^2+Z_i=y_i^3 .
$$
The coefficient lines $\zeta\mathbf F_4$ and $\zeta^{-1}\mathbf F_4$ are disjoint away from zero. On wild inertia the two translation coordinates thus run through $\mathbf F_4^2$, with the product quaternion pairing described in R4-arithmetic §2. The diagonal subgroup of this translation space is maximal isotropic. Its abelian preimage in the acting group has four distinct character lines, permuted transitively by translations by the perfect pairing. Frobenius of $K$ interchanges the towers because $\zeta^8=\zeta^{-1}$, and preserves the diagonal subgroup. Choose one character line and compose a Frobenius lift with a translation to preserve that line. The resulting lift sends $y_1+y_2$ to $y_1+y_2+h$ for $h\in\mathbf F_4$. Choose a residue constant $d$ in an algebraic closure with $d^8+d=h$. Then $d^4+d\in\mathbf F_8$, and the lift fixes $x=y_1+y_2+d$.

The extension
$$
 M=K(x),\qquad x^4+x=(\zeta+\zeta^{-1})/s+d^4+d
$$
is totally ramified of degree four by valuation, with only break one by the translation action over enlarged constants. On inertia the stabilizer of $x$ is the preimage of the diagonal, which is exactly the stabilizer of the chosen line. There is no additional tame action after the cubic step, by the tower equations. The chosen lift therefore shows that the line stabilizer is $W_M$. Thus $P_0|_K=\operatorname{Ind}_{M/K}\rho$ for a line $\rho$.

The upper index change from $K$ to $M$ beyond one is $u\mapsto 1+4(u-1)$. Hence $\rho$ has break three from $3/2$ on $K$. The restriction $V=X|_M$ has break $3/2$ from $9/8$ on $K$. Its last group acts through a single nontrivial scalar character. Indeed $X$ is irreducible on wild inertia, since its degree is a power of two and its odd Swan excludes nontrivial unramified self-twists. The last positive group in its faithful finite image is central in wild inertia by the lower commutator formula. Restriction retains this scalar action by the upper subgroup formula, since the auxiliary permutation breaks are strictly below the break of $X$. Here the determinant-one lifts have finite image, by Schur's lemma on a sufficiently large power of Frobenius and the determinant condition.

Induction in virtual dimension zero now gives
$$
 R_K=W_M(V\rho)/W_M(\rho)^8=1
$$
by (2). This proves the last column of the table.
