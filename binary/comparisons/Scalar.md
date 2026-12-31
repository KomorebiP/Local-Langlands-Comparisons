# The scalar digit by tame lifting and short probes

We retain the partner constructions specified by their **operational rules** in [Assembly](../supplement/Assembly.md), [Binary-two §1](../supplement/Binary-two.md), [Binary-three §2](../supplement/Binary-three.md), [S5-separation §1](../supplement/S5-separation.md) and [S7-upper §5](../supplement/S7-upper.md). We give proofs for the actual tests read by these rules. The argument uses the established local Langlands correspondence (LLC), including the target rank. It never assumes that its answer is the candidate under test. Accordingly this proves a comparison with the established correspondence and makes no claim of an independent derivation of LLC. Identifying every independently named raw arithmetic representative in the historical tables is a different assertion.

**Result.** For residual Swan $j=0,1,2,3,5,7$, the prescriptions below give the established partner, so the scalar twist in Proposition 8.1 has the required factors against all tests. These are $30+1+5+4+16+64=120$ families, with $30+8+24+32+128+512=734$ centered lifts. The remaining residual Swans $4,6$ account for $73+98=171$ families and $208+504=712$ centered lifts. See [Swan four](Four.md) and [Swan six](Six.md) for separate arguments on these strata. At the end we also give a finite rule for them. It does not validate the original type labels in those strata.

## 1. Inputs and normalization

Take $F$ in either characteristic with residue field exactly $\mathbf F_2$, prime $t$ and additive character $\psi$ trivial on the maximal ideal and nontrivial on the ring. All additive characters over extensions are trace pullbacks. Use geometric reciprocity. Write $W$ for the central phase. In level below one, center by a common unramified twist to determinant or central character one. The determinant on inertia is already trivial by integrality of positive character breaks and the binary residue field. An unramified twist of prime value $z$ multiplies a standard root by $z^j$ in our convention.

Use the classical LLC, which matches centers, standard and pair factors, and twists, and the simple-character theory of Bushnell and Kutzko. A useful consequence of [Bushnell–Henniart, *To an effective local Langlands correspondence*, §§2.2–2.3 and 6.1–6.2](https://arxiv.org/pdf/1103.5316#page=41) is the following tame lift rule. See also their note on characteristic, p. 8. Let a degree-eight totally ramified parameter field $K/F$ carry a minimal coefficient $B$ of odd index $j$ and a simple character with field-unit part $\theta$. Let $C/F$ be unramified or totally tamely ramified of degree three. Put $L=KC$. If $X$ is the classical parameter of the supercuspidal, then $X|_{W_C}$ is irreducible, and the corresponding representation over $C$ contains the simple character with coefficient $B$ and principal field-unit part
$$
                        \theta_C=\theta\circ N_{L/K}.
$$

Here is the justification. The index-eight degree and total wild ramification put the endo-class in the totally wild case. The ramification theorem and its degree formula give an irreducible restriction to wild inertia. Alternatively, for odd Swan the unramified stabilizer divides both eight and the Swan, so inertia acts irreducibly. Restriction further to wild inertia has multiplicity one by cyclicity of the finite tame quotient, and the odd orbit size divides eight. Thus restriction to $W_C$ is irreducible. The unique component of $K\otimes_F C$ is $L$, by total wild ramification and the choices of $C$. The tame lift is unique by (2.3.5) and gives the endo-class of the restriction by §6.2. For the concrete character, transfer the original simple character to the lattice chain of $L$ viewed over $F$, with centralizer $\operatorname{End}_K(L)$. In the minimal-stratum definition transfer uses the same character of $U_K^1$ on the centralizer determinant and the trace character on the strict group. Restriction to the $C$-centralizer gives the lift by (2.3.1)–(2.3.2). On $U_L^1$ that determinant is $N_{L/K}$, and the trace uses $\psi_C$. The new index $j_C=e(C/F)j$ is odd, still prime to eight. The order over $C$ is the complete period-eight chain. Conjugacy (2.2.4) realizes this character in the desired representation. No prime value for a lifted type is being posited.

## 2. A one-line integral on the complete chain

Use $\mathfrak P$ for the chain radical over $C$. Put $D=[C:F]$ and use the local prime $\varpi$. The strict simple character on $1+\mathfrak P^{(j_C+1)/2}$ is $1+Z\mapsto\psi_C(\operatorname{tr} BZ)$. The field extension of this character is denoted by $\Lambda_C$. Let $\lambda$ be a line of break $h=1$ or $2$ with linearizing element $\gamma=[z]/\varpi^h$, so that $\lambda(1+w)=\psi_C(\gamma w)$ for $v_C(w)>h/2$. The bracket denotes a residue lift. All occurrences below have $j_C<8h$ or $(j_C,h)=(9,1)$. Put $A=B+\gamma$ and $l=\max(j_C,8h)$.

For the Godement–Jacquet equation with positive trace Fourier kernel, take the inverse character on $1+\mathfrak P^{\lfloor l/2\rfloor+1}$, zero outside, and a normalized coefficient of the type twisted by $\lambda\circ\det$. On this group the character is $\psi_C(\operatorname{tr} A Z)$ since all higher minors have valuation $>h$. The direct integral is positive. Trace duality gives dual support
$$
 A+\mathfrak P^{-\lfloor l/2\rfloor}=A(1+\mathfrak P^{\lceil l/2\rceil}).
$$
The defining type is one-dimensional at the odd index and multiplicity one. The inverse coefficient here contributes $\Lambda_C(A)^{-1}\lambda(\det A)^{-1}$ times the inverse character on $1+Z$. Since $\lceil l/2\rceil\ge(j_C+1)/2$, the $B$ term cancels. The remaining phase, besides $\psi_C(\operatorname{tr} A)$, is that of the sum of
$$
        \psi_C(\gamma\operatorname{tr} Z)\lambda(\det(1+Z))^{-1}.
$$
It depends only on the middle grade. The minor bounds follow by adding chain weights around the cycles of a principal minor.

* At $l=9$ the sum is positive since the determinant correction vanishes on $\mathfrak P^5$.
* At $l=8$ the middle grade is $\mathfrak P^4/\mathfrak P^5$. Its eight coordinates are the shifts by four along the eight graded lines. Diagonal products have valuation at least two. Of the two-cycles only the four opposite pairs can survive, each with one prime factor. All higher minors vanish modulo the square of the prime. Thus the sum factors into four sums $\sum_{x,y\in k_C}\psi_C([zxy])=|k_C|$, all positive.
* At $l=16$ we have $Z=\varpi Z_0$ with $Z_0$ triangular modulo $\varpi$. Hence $\det(1+Z)$ is the product of its diagonal entries modulo $\varpi^3$. On the middle grade the sum is the eighth power of the scalar sum on $\varpi\mathcal O_C/\varpi^2\mathcal O_C$. It cancels when we divide by $W_C(\lambda)^8$, by the ordinary Tate calculation at $\gamma$.

For $j_C<8h$ the pivot $A=\gamma(1+B/\gamma)$ has scalar $\gamma$, on which the centered character is one. The Tate multiplier contributes $\lambda(\gamma)^{-8}\psi_C(8\gamma)$ to the denominator, including the scalar sum just discussed for $h=2$. Thus
$$
 \frac{W_C(X|_{W_C}\otimes\lambda)}{W_C(\lambda)^8}
 =\psi_C(\operatorname{tr} B)\,
 \theta(N_{L/K}(1+B/\gamma))^{-1}
 \lambda(\det(1+B/\gamma))^{-1}.                               \tag{1}
$$
For $(j_C,h)=(9,1)$ divide instead by the untwisted integral at $B$ to obtain
$$
 \frac{W_C(X|_{W_C}\otimes\lambda)}{W_C(X|_{W_C})}
   =\psi_C(8\gamma)\theta(N_{L/K}(1+\gamma/B))^{-1}
                          \lambda(\det(B+\gamma))^{-1}.         \tag{2}
$$
The same calculation at an odd index without the line gives $W_F(\Pi)=\psi(\operatorname{tr} B)\Lambda(B)^{-1}$. These computations use the [Godement–Jacquet functional equation](https://doi.org/10.1007/BFb0070263) and the standard-factor compatibility of LLC. To use (1) over $F$ take the test $\operatorname{Ind}_{C/F}\lambda$ and divide by its eighth power of the standard root. Induction in equal dimensions cancels the induction constants.

## 3. Residual Swan seven

Use the separable model of [S7-upper §§2–5](../supplement/S7-upper.md)
$$
 x^8=t(A_*(x)+x^7),\quad A_*(T)=1+aT+bT^2+cT^3,\quad B=x/t.
$$
Here $a,b,c$ are binary. Let $C/F$ be unramified of degree $f$ and choose the break-one line of digit $z\ne0$ of exact degree $f$. Set $f_z(T)=\prod_{i=0}^{f-1}(1+T/z^{2^i})$. The norm in (1) gives exactly $f_z(x)$ modulo $x^8$. The trace of $B$ is one and
$$
 \det(1+x/[z])=1-t[z]^{-8}(A_*(-[z])+(-[z])^7).
$$
In the determinant character the last monomial cancels the trace sign. Therefore the normalized answer is $H(f_z)$, where, writing $A_*=\sum_{i=0}^3a_iT^i$ and $p_j(f)=[T^j]Tf'/f$,
$$
           H(f)=\theta(f(x))^{-1}(-1)^{\sum_{i=0}^3a_i p_{7-i}(f)}.       \tag{3}
$$
For $4\le r\le7$ the strict character on $1+x^r$ is $(-1)^{(r+1)a_{7-r}}$ by Newton sums modulo $t^2$. The term of degree $r$ in the logarithmic derivative adds $r a_{7-r}$, and all higher terms start at degree eight or more. Consequently $H(1+T^r)=(-1)^{a_{7-r}}$. Thus $H$ determines all three bits and then $\theta$ on the entire unit quotient. For each polynomial the strict character on $U_K^4$ has eight extensions on the principal units modulo $x^8$, giving 64 choices. They are distinct because their three observable probes, on $1+T,1+T+T^2,1+T+T^3$, recover $H$ by the primitive-character decoder in Section 7. In these coordinates the values on $1+T^j$ for $j=1,3,5,7$ are respectively $U^{-1}(-1)^{1+a+b+c}$, $V^{-1}(-1)^a$, $(-1)^b$, $-1$, matching the proposed rule. The standard root picks the lift since $7$ is prime to $8$.

For clarity, this argument reads the arithmetic label by the three actual pair factors. It needs no unproved assertion that a separately presented Fourier line or a raw example carries a particular table identifier.

## 4. Residual Swans three and five

Write $x^8=t A(x)$, where $A(x)=1+a x+x^7$ at $j=3$ and $A(x)=1+a x+b x^2+x^7$ at $j=5$. Use $B=x^{-j}$, $U=\theta(1+x)$ and $z_0=\Lambda(x)$. The reciprocal polynomial is $T^8+aT^7+bT^6+T-t^{-1}$, with $b=0$ at $j=3$. Newton sums give $\psi(\operatorname{tr} B)=(-1)^a$ in both cases. At $j=3$, $\theta(1+x^2)=(-1)^a$ and $\theta(1+x^3)=1$. At $j=5$ its values on $1+x^3,1+x^4,1+x^5$ are $(-1)^a,(-1)^a,1$. In either case the principal unit group modulo the strict cut is cyclic generated by $1+x$, of order two or four respectively. Consequently
$$
\begin{array}{c|ccc}
 j & U & z_0^8 & W\\ \hline
 3 & U^2=(-1)^a & U^a & (-1)^a z_0^3\\
 5 & U^4=(-1)^a & U^{a+2b} & (-1)^a z_0^5 .
\end{array}
$$
Indeed $z_0^8=\theta(A(x))$ by centering. At $j=5$ replacing $A$ by $(1+x)^a(1+x^2)^b$ changes only a term in the kernel, since for $a=b=1$ the extra correction in degrees three and four has the same coefficient in each degree. Powers of two in $\mathcal O_F$ have $x$-valuation at least eight when nonzero.

Let $C=F(\varpi)$ with $\varpi^3=t$. This is totally tame. In both cases put $\lambda(\varpi)=-1$. At $j=3$ take the line of break one with $\lambda(1+\varpi)=-1$. At $j=5$ take the line of break two with $\lambda(1+\varpi)=i$ and $\lambda(1+\varpi^2)=-1$. As $v_C(2)\ge3$ in mixed characteristic these prescriptions make sense. The leading linearizing element is $\gamma=\varpi^{-1}$ or $\varpi^{-2}$, respectively. The trace character is unchanged on residue signs. Both induced tests are irreducible because the three conjugate last characters over the tame Galois closure are distinct. The induction determinant is trivial since the tame cubic permutation determinant is the unramified sign and the line restricts to the unramified sign. At Swan one this is the orbit of $D_3$, and its centered choice is immaterial since the pair Swan nine is divisible by three.

**Swan three.** In (2) the field norm is
$$
 1+x^9/t=1+x A(x),\qquad \theta(1+x A(x))=U(-1)^a .
$$
Also $\lambda(\det B)=-1$ since $N_{K/F}x=-t$, and
$$
 \det(1+x^3/\varpi)\equiv 1+(1+a)\varpi\pmod{\varpi^2}.
$$
For the last computation take the resultant with $y^3=-\varpi$. Factoring out $y^8$ leaves the product over the three conjugates of $1+y+a y^2+y^8$. The coefficient of $y^3$ modulo two is $1+a$, and all terms of nonmultiple degree vanish in the product. Thus $\lambda(\det(B+\gamma))=(-1)^a$. Also $\psi_C(8\gamma)=1$. To change from (2) to the ground quotient, take $\mathcal P=\operatorname{Ind}_{C/F}1$. By induction in dimension zero,
$$
 \frac{W_F(X\otimes\operatorname{Ind}\lambda)}{W_F(X)^3}
 =
 \frac{W_C(X|_{W_C}\otimes\lambda)}{W_C(X|_{W_C})}
 \frac{W_F(X\otimes\mathcal P)}{W_F(X)^3}.
$$
The last factor is $-1$ by tame twisting, since $\det\mathcal P$ is the unramified sign and $\operatorname{Sw}X=3$ (or apply [Deligne–Henniart 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) to $\mathcal P-3$). We obtain exactly $g=-U^{-1}$ of Binary-three. The four choices of $U$ give the four orbits. The standard value fixes the lift.

**Swan five.** For the ground break-one line with $\gamma=t^{-1}$,
$$
 1+tB\equiv1+x^3+a x^4+(a+b)x^5\pmod{x^6}
$$
has $\theta$-value one. The determinant is $1+bt$ modulo $t^2$. Indeed $\det(1+tB)=\prod_{y^5=-t}(y^8-t A(y))/(-t)$. Substituting $y^5=-t$ leaves $\prod_{y^5=-t}(A(y)+y^3)$. In characteristic two the degree-five coefficient is $b$, by the logarithmic derivative of $1+a y+b y^2+y^3$ or direct multiplication. This gives $h=(-1)^{a+b}$ by (1).

Over the tame cubic use $\gamma=\varpi^{-2}$. Now
$$
 N_{L/K}(1+B/\gamma)=1+t^2 x^{-15}=1+x A(x)^{-2}
 \equiv1+x+a x^3+(a+b)x^5\pmod{x^6}.
$$
Dividing by $1+x$ introduces the same coefficient $a$ in degrees three and four, so the unit value is $U$. The remaining determinant is
$$
 \det(1+\varpi^2 B)
 \equiv 1+(1+b)\varpi+(a+b+ab)\varpi^2\pmod{\varpi^3},
$$
with coefficients read modulo two. To see this take the resultant as above with $y^5=-\varpi^2$. The denominator $N(x)^5=(-t)^5$ cancels the five factors $-t$. Thus with $r^5=\varpi$ the product to the required order is
$$
 \prod_{\xi^5=1}\bigl(1+\xi r+a\xi^2 r^2+b\xi^4r^4\bigr)
                  \pmod{2,r^{11}}.
$$
Here $y$ runs through the conjugates of $-r^2$. For $(a,b)=00,01,10,11$ the coefficients of $(r^5,r^{10})$ are respectively $(1,0),(0,1),(1,1),(0,1)$. This computation suffices because the resulting polynomial is integral in $\varpi$ and $v_C(2)\ge3$. Formula (1) gives
$$
 q=U^{-1}i^{b-1}(-1)^{b(1+a)} .
$$
Hence $q^4=(-1)^a$, $h q^4=(-1)^b$ and then $q$ recovers $U$. These are precisely the three evaluations in S5-separation. The two bits and the four values of $U$ for each pair give 16 distinct inertial orbits. The standard root again determines the lift.

## 5. Counts and the first three layers

Write $T_q(n,j)$ for the count up to unramified twisting of irreducibles remaining irreducible on inertia. [Henniart, Théorème 1.3](https://www.numdam.org/article/ASENS_1988_4_21_4_497_0.pdf#page=3) gives
$$
 \sum_{d\mid n}\sum_{0\le k\le dj/n}T_q(d,k)=(q-1)q^j .
$$
At a step $j>0$ only divisors with $n/d\mid j$ contribute to the difference. This gives $T_2(8,j)=2^{j-1}$ for odd $j$, exhausting the lists above, and $T_2(8,2)=2-1=1$. In general a stabilizer of order $s$ forces $s\mid\gcd(n,j)$ by determinant and standard unramified change laws. For $j>0$ the exact-$s$ count is
$$
 \frac1s\sum_{b\mid s}\mu(s/b)\,T_{q^b}(n/s,j/s).
$$
Indeed restriction to inertia gives a Frobenius orbit of $s$ irreducibles, each of which extends to its stabilizer, uniquely up to unramified twist. Its orbit size is the least $b$ for which it extends to the unramified field of degree $b$. This proves the formula by inversion and also the counts at $j=4,6$. The argument for finite residue extensions does not require choosing any explicit assignment of their positive-depth partners.

At $j=0$ use [Mieda, Theorem 5.3](https://arxiv.org/pdf/1605.00511#page=36). This gives the Green label with the unramified sign $(-1)^7$ on the prime as in Assembly. The 30 orbits are the regular character orbits $(255-15)/8$. At $j=1$ the fixed center and standard root already determine the type by [Bushnell–Henniart, *Langlands parameters for epipelagic representations*, §2.2](https://arxiv.org/pdf/1302.4304#page=6) since the residue-unit group is trivial. This also supplies the unique centered rank-four Swan-one lift $D$ with standard root one. It is self-dual by the epsilon duality identity and uniqueness.

At $j=2$ there are four orbits of stabilizer two. In the unramified quadratic extension $E/F$ take the rank-four Swan-one inducing entry $A$ with residue determinant $\xi$ and twisting element $t/[a]$. Its determinant at $t$ is one after centering downstairs, since unramified induction has sign to the fourth power. By the preceding epipelagic result the element $a$ is the affine label of the simple character over $E$ (its coefficient has determinant $[a]/t$ modulo principal units). The nine choices $(a,\xi)$ have exactly one Frobenius-fixed pair $(1,1)$, leaving four regular pairs up to conjugacy. The Frobenius-fixed simple character is precisely the case $a=1$. Here fixed refers to the endo-class. By the tame-lift diagram of §1 its descended endo-class has residue degree one for $a=1$ and two otherwise. Indeed the lift has degree four, totally ramified, and the two conjugate lifts of a residue-degree-two class are distinct by (2.3.5). Thus the single $a=1$ orbit is the split $B_*$ with field degree four and residue multiplicity two. The other three have field degree eight with residue degree two.

Here is also a direct way to distinguish those three orbits. BH §2.2, applied upstairs in the pure rotation model, gives $W_E(A)^4=\xi(a)^{-1}$ by taking the fourth power of the inverse rotation scalar. Induction gives $W_F(\operatorname{Ind} A)=W_E(A)$ since the unramified induction constant occurs to the fourth power. On the split side of [Standard §2.1](../supplement/Standard.md) the rotation $\beta$ has trace zero, $\beta^4=t^{-1}\operatorname{diag}([a],\ldots,[a])$. The GJ integral on the first chain group has dual support $\beta(1+\mathfrak P)$. The strict characters cancel and the rotation acts by the scalar $b$, giving $W=b^{-1}$ and $b^4=\xi(a)$. To see the type prescriptions directly, the nonscalar leading matrix has centralizer residue group $\mathbf F_4^\times$ with its three characters. The scalar leading matrix has residue group $\mathrm{GL}_2(\mathbf F_2)$ with one cuspidal, the sign. At this index $H^1=J^1=1+\mathfrak P$ for the period-four chain and the trace character extends by the trivial action on the finite centralizer lifts. This extension differs from a beta extension by a determinant character. In the nonscalar case this follows already because the residue group is abelian of dimension one over $\mathbf F_4$. In the scalar case an upper elementary lift can be conjugated by a field-linear diagonal into the principal group, where the trace character is trivial on that unipotent. The centralizer intertwining property of a beta extension therefore makes its value on the elementary lift one. These lifts generate the finite group. Thus taking all three characters in one case and the sign in the other gives exactly the indicated types. The three distinct fourth powers separate the $B_i$ for $a\ne1$. On each orbit the standard value separates all four centered lifts by the shift exponent two. This identifies the operational prescription of Binary-two on those four orbits.

For the unique stabilizer-one orbit $P$ we can even dispense with the calculation of the contact Swan. Duality preserves this orbit and it has exactly two self-dual representatives, exchanged by the unramified sign. Their factors against the matching $D$ must differ. Indeed, all other test levels have even pair Swan $\max(2r,8w)$ for rank $r\le4$ and test Swan $w$. At equal levels there is only the rank-four Swan-one orbit, by the count above. Thus failure to distinguish the two representatives at $D$ would imply equality of all half-rank gamma factors after unramified translation of tests, contrary to [Jacquet–Liu, Theorem 1.3](https://arxiv.org/pdf/1601.03656#page=3) and multiplicativity. We used that LLC realizes every test and matches the center, and that the two representatives have equal determinant. The pair Swan at $D$ is consequently odd. The two signs of $W(P\otimes D)$ are $+1,-1$ since these pairs are self-dual and the determinant at $-1$ is one. Thus matching the self-dual representative of root one against $D$ is exactly the classical choice on both sides. All its translates then agree. This proves the operational rule without needing a particular raw presentation of the unique orbit.

## 6. Finite fallback for residual Swans four and six

There is an unconditional finite selection rule for the remaining two layers using classical LLC. This alternative must be distinguished from proving the displayed labels in the earlier tables. In a fixed centered block of Swan $j$ match the rows on the two sides by the actual gamma factors of tests of ranks $r=1,2,3,4$ with
$$
                  w\le\left\lfloor rj/4\right\rfloor.
$$
For $j=4$ the inclusive upper bounds are $(1,2,3,4)$ and for $j=6$ they are $(1,3,4,6)$. Center each test at its prime. The tables are finite by the same counting argument, and the ranks one through four may be taken with their established partners. Existence of an equal row follows from LLC. For uniqueness use [Deligne–Henniart 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) on the difference of two arithmetic rows of the given block against a higher test, since $w/r>2j/8$ and the virtual determinant is one. Both tensor products have the higher slope and trivial Euler factors. This gives equality for every omitted test. Apply this to inverse LLC images of split rows, then use local converse as above. Consequently the search always has one answer, independent of centering. The proof imports existence in rank eight. A different proof would be needed to identify a prescribed old row without using its actual factors.

One smaller consequence for the original tables follows immediately. Every stabilizer-one residual row of Swan four or six has an odd pair Swan against at least one equal-level test. Compare its sign translate as in §5. The only possible pivots at Swan four have $(r,w)=(2,1),(4,2)$, and those at Swan six have $(r,w)=(4,3)$. This forces detection of the sign once the inertial partner and the other prime ambiguities are settled. It does not specify which test is the pivot. A complete proof for the old assignment still needs to identify the inertial labels and the choice among other lifts in these two strata.

Finally, on every proved row multiply the arithmetic entry by the binary break-one character trivial on $t$, and the split entry by its determinant twist. Classical LLC commutes with that operation. This gives the scalar row of Swan eight with all test conductors allowed.

