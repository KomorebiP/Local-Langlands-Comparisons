# A half-integral break against a line of Swan three

Local arithmetic argument for review · 30 December 2026

I give a second way of treating the torsion-one quartic test in the binary Swan-three calculation. The intermediate sign in this argument need not be one for an individual inducing line. It becomes one after the dimensions are combined.

## 1. The endpoint

Let $K$ be a local field of characteristic two with residue field $k$. Normalize $\psi_K$ to be trivial on $\mathfrak p_K$ with the absolute trace sign $\Psi$ on $k$, and use its trace pullbacks on extensions. Let $\rho$ be a finite-order character of break three and let $c$ have valuation $-3$ with
$$
 \rho(1+x)=\psi_K(cx)\qquad(v_K(x)\ge2).
$$
Let $V$ be a finite-image Weil representation of dimension $d$, pure break $3/2$, on whose last upper group $G^{3/2}$ the action is by one nontrivial scalar character. I obtain
$$
 W_K(\rho\otimes V)=W_K(\rho)^d\quad\text{if}\quad
 4\mid d,\qquad \det V=1. \tag{1}
$$
The determinant condition makes (1) independent of the choice of additive character. Here $W$ denotes the epsilon value at $1/2$.

Use the finite quotient cut out by $V$. The last ramification group is central in the image by the scalar assumption. By [Deligne–Henniart, Proposition 2.2](https://publications.ias.edu/sites/default/files/Number43.pdf#page=13), express $V$ as an integral virtual combination of inductions of lines $\xi$ from $L/K$ whose subgroups contain this group and on which the lines are nontrivial there. Projecting onto the given scalar character keeps exactly the lines with this same restriction, since the group is central.

Write $e,f$ for ramification and residue degrees, $D=v_L(\mathfrak D_{L/K})-e+1$ for the excess different, and put $h=3e/2$. The normal closure of $L/K$ has last upper break strictly below $3/2$, since the last group acts trivially on all its cosets. Thus the upper index change at $3/2$ and above is $x\mapsto ex-D$ by [Deligne–Henniart §3](https://publications.ias.edu/sites/default/files/Number43.pdf#page=14). In particular
$$
 a=\mathrm{Sw}(\xi)=h-D,\qquad
 b=\mathrm{Sw}(\rho_L)=2h-D,\qquad \rho_L=\rho\circ N_{L/K}.
$$
Thus $a$ is positive and integral, $e$ is even, and $D\ge1$. The conductor ideal of $\psi_L$ is $\mathfrak p_L^{1-D}$. Write
$$
 \xi(1+x)=\psi_L(\delta x)\qquad(v_L(x)\ge a),\qquad v_L(\delta)=-h.
$$
This defines the leading digit of $\delta$ by the nonzero linear character on that grade.

**The common digit.** In a common normal overfield $M$ of all the $L$ within the field cut out by $V$, take their compositum including all conjugates. It still has last upper break strictly less than $3/2$. On the top unit digit at $a_M=3e(M/K)/2-D_{M/K}$ the characters pulled back from the various $\xi$ agree. Indeed they agree on $G_K^{3/2}$, now the upper group of $M$ at $a_M$, by the subgroup formula and the local reciprocity filtration. The norm from $M$ to each $L$ on this grade is the trace modulo $\mathfrak p_L^{a+1}$ after subtracting one. This is [Deligne–Henniart, Proposition 3.8 and Corollary 3.12(i)](https://publications.ias.edu/sites/default/files/Number43.pdf#page=19) above the last break of $M/L$, with truncated exponential $1+x$ in characteristic two. Hence all the $\delta$ have the same leading term in $M$, by trace transitivity and nondegeneracy of the last residue pairing. The same comparison includes all conjugates since the scalar character is invariant. Consequently
$$
 \kappa=\overline{\delta^2/c}\in k^\times
$$
is independent of the line. In particular if $k=\mathbf F_2$ this conclusion is just $\kappa=1$.

**The ratio on a line.** Write $e_2(z)$ for the second elementary symmetric sum of the conjugates in $L/K$. For $v_L(z)\ge h$ the trace has valuation at least two over $K$ by the trace ideal formula, $e_2(z)$ has valuation at least three, and every higher term has valuation at least five. Thus
$$
 \rho_L(1+z)=\psi_L(cz)\psi_K(c e_2(z)).
$$
The last sign is one at $v_L(z)>h$. For $z=\delta/c$ it is
$$
 \psi_K(c e_2(z))=\Psi\left(\binom{ef}{2}\kappa\right)
                 =\Psi(\kappa)^{ef/2}. \tag{2}
$$
Indeed every conjugate has the same initial term on the common field, and $cz^2$ has residue $\kappa$. The binomial coefficient is taken modulo two.

In the two Tate sums for $\xi\rho_L$ and $\rho_L$ write the additive argument as $cu$ with $u$ a unit. This is the correct valuation since $1-D-(b+1)=-2h$. The ratio of the exterior character factors is $\xi(c^{-1})$. Average both sums by the units $1+\mathfrak p_L^{h+1}$. The inner summands can survive only at $u=1+v$ with $v_L(v)\ge a$, since $v_L(c)=-2h$ and $\psi_L$ has conductor ideal $\mathfrak p_L^{1-D}$. Now multiply $u$ by $1+z$ for $z=\delta/c$. This extra unit is invisible to $\xi$ since $h>a$. The common change of the summand is
$$
 \psi_L(\delta v)\psi_K(c e_2(z))^{-1}.
$$
It is constant along the orbits of this multiplication since $v_L(\delta z)=0\ge1-D$. Therefore averaging once more retains only the cosets where $\xi(u)=\psi_L(\delta v)=\psi_K(c e_2(z))$. The quotient of the nonzero sums is
$$
 \frac{W_L(\xi\rho_L)}{W_L(\rho_L)}
 =\xi(c^{-1})\Psi(\kappa)^{ef/2}. \tag{3}
$$

**Reassembly.** Let $\Theta=\operatorname{Ind}_{L/K}1$. Its largest break is strictly below $3/2$. Strict [Deligne–Henniart 4.6–4.7](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) therefore gives
$$
 W_K(\rho\otimes\Theta)/W_K(\rho)^{ef}=\det\Theta(c^{-1}).
$$
By induction in dimension zero, (3) is also the ratio comparing $\rho\otimes\operatorname{Ind}\xi$ with $\rho\otimes\Theta$. The induced determinant formula combines the two evaluations at $c^{-1}$ into $\det(\operatorname{Ind}\xi)(c^{-1})$. Taking the product with the integral Brauer coefficients gives the claimed formula (1), since the remaining sign is $\Psi(\kappa)^{d/2}$.

## 2. Application to the quartic of torsion one

Work first over $F=\mathbf F_2((t))$. Take a normalized rank-eight input $X$ of Swan three, and the orthogonal quartic $P$ of [R4-arithmetic §2](R4-arithmetic.md) before its final unramified twist. I claim
$$
 W_F(X\otimes P)=W_F(P)^8. \tag{4}
$$
The input $X$ is irreducible on wild inertia since its self-twist order divides both eight and three and its rank is a power of two. Indeed the remaining orbit of wild constituents under tame inertia has odd order dividing eight and multiplicity one by cyclicity. Its last group acts by scalars by centrality in wild inertia and Schur's lemma. It has finite image by the determinant normalization and irreducibility. These properties are retained on the last group whenever we restrict over fields whose normal closure has smaller last break.

Pass to $K_0=F(w)$ with $w^3=t$. I first establish that $P|_{W_{K_0}}$ is induced from a line over a totally ramified extension $K/K_0$ of degree four with last upper break one in the normal closure. The two quaternion towers of R4-arithmetic have projective translation spaces $A_1,A_2$, both two-dimensional over $\mathbf F_2$. On $K_0$ the projective inertia is their direct sum by the two independent simple-pole subspaces of [R4-arithmetic §2](R4-arithmetic.md). There is no remaining tame inertia in this image. Its only positive break is one. The commutator pairing of lifts is the orthogonal direct sum of their two nondegenerate alternating pairings.

A Frobenius lift acts on this space in the form $(x,y)\mapsto(By,Cx)$ by tensor induction, with $B,C$ isomorphisms. Its square on the second factor has order three. Indeed the pole coefficients of that factor are $\rho_0^2\mathbf F_4$ with $\rho_0^3$ of order three. Fourth-power Frobenius fixing $w$ multiplies them by $\rho_0^6$, of order three. Passage to the dual gives the same order. Write $H=(CB)^2B^{-1}$. Then $HBH=C$, so its graph in $A_1\oplus A_2$ is invariant. It is isotropic since every isomorphism of two-dimensional binary symplectic spaces preserves the pairing.

The preimage of this graph acts on four lines with distinct characters. Indeed it is abelian, and the commutator pairing gives a transitive orbit of four characters from any one eigenline. The dimension is four. Thus the stabilizer of one line defines the required field $K$ and the character on that line gives the inducing character $\rho$. Inertia alone is transitive and its action on the four lines factors through the translation quotient by the graph. This proves the stated degree and ramification facts about the line permutation field.

Over $K_0$, $P$ has break $3/2$ and $X$ has break $9/8$. Beyond one, the index change to $K$ is $x\mapsto1+4(x-1)$ since the inertia of the line permutation field is the regular translation quotient of order four. The line $\rho$ therefore has break three. The restriction of $X$ to $K$ has break $3/2$ and the same scalar action on its last group. Formula (1) applies with $d=8$. Induction back to $K_0$ gives (4) over that field, the induction constants canceling between two representations induced in the same dimension.

Finally the cubic permutation determinant is the unramified quadratic. The exponents for $P$ and $X\otimes P$ are two and sixteen, so this determinant contributes one in both tame comparisons by Deligne–Henniart 4.6. The induction constants cancel in the quotient. The ratio of the two sides of (4) therefore has cube one. By [Deligne–Henniart 4.2](https://publications.ias.edu/sites/default/files/Number43.pdf#page=20) applied to $X-8\mathbf1$ against $P$, it also has order a power of two since $3/8<1/2$ and $\det X=1$. This proves (4).

The calculation persists under unramified shifts of $P$ since both sides have exponent sixteen in the shifting scalar. All input breaks are below one, so the length-one arithmetic comparison of [Dyadic §4](Dyadic.md) carries the result to every local field with two residue elements.
