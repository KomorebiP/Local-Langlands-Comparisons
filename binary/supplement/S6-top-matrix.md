# Rank eight at Swan six, the binary matrix conductor table

Research argument for review · 30 December 2026

Let $F$ have residue field $\mathbf F_2$, in either characteristic. Fix a prime $t$ and an additive character of conductor ideal $\mathfrak p_F$. I count supercuspidals up to unramified twist, writing $t_0$ for the number of unramified self-twists. There are four inertial tests of rank four and Swan three. Each row gives the **pair Swan exponents** against those tests in increasing order.

| $t_0$ | Matrix construction | Inertial classes | Pair Swans |
|---:|---|---:|---|
| 1 | Critical index 1 | 4 | $19,20,22,22$ |
| 1 | Critical index 3 | 8 | $21,21,22,22$ |
| 1 | Critical index 5 | 16 | $23,23,23,23$ |
| 2 | Repeated quartic | 4 | $18,20,22,22$ |
| 2 | Residue degree two, binary second digit | 6 | $20,20,22,22$ |
| 2 | Residue degree two, nonbinary second digit | 12 | $22,22,22,22$ |
| 2 | Nonbinary leading label | 48 | $24,24,24,24$ |

Thus all **28** torsion-one classes and **22** of the 70 torsion-two classes have strict cancellation against every quartic. The remaining **48** have none against any quartic. Add 32 for ordinary conductors. There are eight centered lifts per torsion-one class and four per torsion-two class. Their centers are trivial on units by the level and residue field. I use split representation theory and the local counts in [Geometry-route §1](Geometry-route.md). Phase comparison remains separate.

## 1. The top digit and the distance

Write $\mathfrak A$ for a chain order of period $e$, $\mathfrak P^j$ for shifts by at least $j$ chain steps and $U^j=1+\mathfrak P^j$ for $j>0$. In a simple stratum of index $m$ and parameter $A$, the character on every $U^j$ with $j>m/2$ is
$$
 1+X\longmapsto \psi(\operatorname{tr}(AX)).                    \tag{1}
$$
Indeed $H^j=U^j$ at those indices and the defining recursion adds the trace of the successive differences. This includes nonminimal parameters and transfers to repeated or staggered chains. See [R, Local input 16.1(i)–(ii)](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=87) for the recursion with the references to BK 3.1–3.2, and [Bushnell–Henniart §5.1](https://arxiv.org/pdf/1510.01528v2#page=21) for simultaneous realizations. The trace annihilator of $\mathfrak P^j$ is $\mathfrak P^{1-j}$ by the chain coordinates. Thus on a common chain equality in (1) means equality of parameters modulo $\mathfrak P^{1-j}$.

More precisely, the distance $x$ of the two endo-classes is the least $l/e$ such that the restrictions to their $H^{l+1}$ intertwine, equivalently are conjugate, by (5.1.1) there. For $j>m/2$ this gives $x\le(j-1)/e$ exactly when the trace characters on $U^j$ are conjugate. Here I use intertwining implies conjugacy on the common order as in BK 3.5.11. Once the restrictions agree by order-unit conjugacy at an earlier index, restrict further to $U^j$. Conjugacy on $U^j$ itself can only be by a chain normalizer since the left order of $\mathfrak P^j$ is $\mathfrak A$. For the full characters the order-unit form of conjugacy is recalled in [Bushnell, p. 12](https://maths.dur.ac.uk/events/Meetings/LMS/2011/GRAF11/papers/bushnell.pdf#page=12).

All tests at the same level $3/4$ in ranks below eight are quartic of Swan three. Each has degree and ramification index four, with minimal parameter. Thus its structure function is $9/16+x/4$ for $0\le x\le3/4$, by the slope and the value at $3/4$. I label tests by the endo-class of their **dual**, so that the conductor formula [Bushnell–Henniart (5.4.1)](https://arxiv.org/pdf/1510.01528v2#page=24) reads
$$
 \operatorname{Sw}(\pi\times L)=18+8x.                            \tag{2}
$$
Here $x$ is the distance between the row and the stated test label, at most $3/4$ by the ultrametric through the zero class. Dualizing permutes the four labels. The unequal-level rule gives $\max(6r,8w)$ for every test of rank $r<8$ and Swan $w$ with $w/r\ne3/4$.

On a period-four chain the leading symbol of $A$ has degree $-3$. Define its label to be the residue of $t^3 A^4$ on grades, up to Frobenius. This operator is integral in the parameter field, acting by its residue on each graded component. The leading symbols are invertible maps cycling the four grades. Their conjugacy under the product of the four residue general linear groups is equivalent to conjugacy of the return map around that cycle, with the power of $t$ removed. Choose a basis on the first grade and transport it to the other three. For the binary quartic tests the return is one, also upon transfer to a chain with two-dimensional grades, where it is the identity. In this period (1) at $j=3$ proves strict cancellation if the leading label is one. A nonbinary label gives an irreducible quadratic return on a binary grade of dimension two. It cannot match the identity. Alternatively the parameter of residue degree two is then minimal over $F$ by the coprimality of 3 and 4 and the residue generator criterion. Its slope $1/8$ up to $3/4$ excludes agreement below that cut with a quartic, by [Orientation §§2–3](Orientation.md).

For the torsion-one octic the common period is eight. Its degree and ramification index are eight. Realize a quartic test on two copies of its parameter line, staggering the ideal chains by one step so that a quartic prime translates by two steps in the combined chain. This is an order normalized by the quartic field, so transfer gives the same endo-class. Both indices are six on this complete chain. Every invertible degree $-6$ symbol is the same since each binary grade has dimension one. Formula (1) at $j=6$ therefore gives $x\le5/8$ even for the nonminimal octic stratum. This proves the top cancellation directly.

## 2. The four tests and the two lower digits

Work over $F$ or its unramified quadratic $E$, with residue field $k$ of size $q$. On a complete chain of period four put $\delta e_i=e_{i+1}$, $e_{i+4}=te_i$. For each nonzero label $d\in k^\times$ choose a multiplicative lift $s$ with $\bar s^4=d$, possible since fourth power is bijective. Normalize the leading shift to $s\delta^{-3}$. At the next grade, $-2$, the change under conjugation by $1+X$ of shift one is the commutator of its leading symbol with $s\delta^{-3}$. On four digits this is a nonzero scalar times cyclic differencing. Hence modulo this conjugation exactly the sum $b\in k$ of the four second digits remains. The stabilizer at grade zero consists of simultaneous scalars and does not change this sum. Chain rotation does not change it either. Representatives have just one nonzero second digit if $b\ne0$.

Each such pair $d,b$ gives $q$ classes. To see this, let $\gamma$ be the representative with higher digits zero. Its leading shift is coprime to four, so the first four powers generate a field by the distinct valuations of their leading actions. The index-three minimal construction gives
$$
 H^1=J^1=U_{F'[\gamma]}^1 U^2,\qquad F'=F\ \text{or}\ E.
$$
The trace on $U^2$ extends by the $q$ choices on the field principal units modulo their second group, by the minimal simple character rule. The $q$ characters are inequivalent. An order unit preserving the $U^2$ character must have scalar leading action and, after removing it, a shift-one symbol commuting with the cyclic shift. These two terms can be matched by a field unit, leaving $U^2$. This stabilizer preserves every extension. By the order-unit conjugacy criterion, no two of them have the same endo-class. Distinct $d,b$ are already distinguished on $U^2$. These exhaust the count since [Geometry-route (1)](Geometry-route.md) gives $(q-1)^2q^2$ inertial classes and each full totally ramified endo-class contributes $q-1$ residue characters.

Thus over $E$ there are **16 endo-classes and 48 inertial classes per leading label**. Over $F$ there are four tests, grouped into two pairs distinguished by $b=0,1$. Within a pair the two distinct classes have distance exactly $1/4$, since they agree on $U^2$. Between the pairs the distance is $1/2$, since they agree on $U^3$ but cannot agree on $U^2$.

One can identify the two binary pairs intrinsically. Take $u=t\gamma$, a quartic prime. The two choices of $\theta$ satisfy
$$
 \theta(1+u)^2=\psi(\operatorname{tr}(t^2\gamma^3))=(-1)^b .
$$
Indeed $2u$ has shift at least five in mixed characteristic and disappears. The degree-zero trace of $t^2\gamma^3$ is the sum of the three ways to use one second digit, hence $3b=b$ modulo two. On $U^2$ the trace character already has values in the signs. Thus $b=0$ gives the two self-dual inertial classes and $b=1$ gives the pair interchanged by duality. For any lower correspondence respecting duality these are respectively the $R$ pair and the $C$ pair of [S6-wild §1](S6-wild.md). In naming the nearest label in the $C$ pair, remember that (2) uses the dual test.

## 3. Torsion two

The split parametrization gives ramification index four. The degree is four or eight and the residue degree one or two. By [Bushnell–Henniart (2.3.1)–(2.3.4)](https://arxiv.org/pdf/1103.5316v2#page=16), the corresponding endo-classes are the Frobenius orbits of the totally ramified quartic classes over $E$. The orbit size is the residue degree by the description via components of $E\otimes_F F[A]$ in [§4.6](https://arxiv.org/pdf/1510.01528v2#page=19). Restriction to the interior uses the same parameter with the trace pullback character. Thus the above leading residue is exactly the one read upstairs, with either embedding.

The four fixed classes come from the four binary quartics and have leading label one. At multiplicity two there is one regular residue-character orbit for each, since the two nontrivial characters of $\mathbf F_4^\times$ are exchanged. Formula (2) and §2 give $18,20,22,22$. Each nonfixed orbit contributes three inertial classes by the full-degree residue datum in [Geometry-route §1.2](Geometry-route.md). The two nonbinary labels are exchanged and give $16\cdot3=48$ such rows. Of label one there are $(16-4)/2=6$ nonfixed orbits, giving another 18. This already proves the $48+22$ split.

For the refinement, on the $d=1$ classes the normal form of §2 is achievable by $E$-linear conjugation on the actual period-four chain over $F$. Indeed the chosen interior character has the same trace restriction on $U^2$ over $E$ as its normal form up to order-unit conjugacy, determining the two highest digits of the $E$-linear operator. Equivalently apply the cyclic differencing directly to this operator. Thus downstairs its first digit is $\delta^{-3}$ on the two-dimensional grades and its second sum is multiplication by $b$. If $b$ is binary, these two symbols agree with the transfer of either binary test in that group, giving $x\le1/4$. Equality follows from the different full degrees. For the opposite group, or when $b$ is nonbinary, $x=1/2$. In fact any grade-zero conjugator preserving the leading shift is a single common binary invertible matrix. It conjugates the second sum while a shift-one correction adds a cyclic difference of matrices, leaving the sum unchanged. Multiplication by $b\notin\mathbf F_2$ cannot become a scalar matrix this way.

For each binary $b$ there are four classes upstairs, exactly two fixed by descent of the two tests in that group. The remaining two form a single orbit, contributing three rows. The eight classes with nonbinary $b$ give four orbits and twelve rows. This gives all three strictly cancelling torsion-two patterns in the table.

## 4. The possible torsion-one patterns

Write $r=-k_0(A,\mathfrak A)$. The index-six parameter is nonminimal. A proper approximation at the critical cut has level $3/4$, hence ramification index divisible by four and degree a proper divisor of eight. It is therefore a binary quartic $\gamma$. By [Orientation §§2–3, especially (4)](Orientation.md) the distance to that class is $r/8$ and $r$ is odd. Thus $r=1,3,5$. For every quartic $\Gamma$ the distance to it is
$$
 \max\left\{r/8,\ \mathbb A(\Theta_\gamma,\Gamma)\right\},
$$
since the two entries are distinct by parity. Together with §2 this proves the three displayed shapes. The total number is $2^5-2^2=28$ by Geometry-route (1). I count the shapes separately below using a finite group calculation.

## 5. Counting by restriction on the complete period-eight chain

I use a split version of the twisted class count of [Geometry-route §1.1](Geometry-route.md). In this section $\delta$ is the one-step shift on the complete period-eight chain, $\delta^8=t$. Its order units are $I=U^1$ since all residue grades are binary lines. Put $G=I/U^7$. Conjugation by $\delta$ gives an automorphism of $G$. I regard $G\delta$ as a formal coset, lifting its elements when necessary to actual shifts $y=i\delta$, $i\in I$.

### 5.1. Which representations are counted?

For any $j\ge1$ every centralizer in $I/U^j$ of such a shift has size $2^{j-1}$. Indeed for $g\in I$ commuting with $y$ modulo $U^j$, its first nonconstant digit below $j$ is constant around the chain since it commutes on grades with the one-step shift. Subtract that digit times the corresponding power of $y$ and repeat. Thus the centralizer modulo $U^j$ consists precisely of the reductions
$$
 1+\sum_{a=1}^{j-1}c_a y^a,\qquad c_a\in\{0,1\}.
$$
In particular every centralizing element modulo $U^j$ lifts to one commuting exactly with $y$. Counting conjugacy classes in the coset as in Geometry-route gives $2^{j-1}$ shift-fixed irreducibles of $I/U^j$. Subtracting the counts for $j=7,6$ gives 32 such irreducibles on $G$ nontrivial on $U^6$.

These 32 are accounted for by the 28 totally ramified octic classes and the four staggered quartic classes. For each realize a simple character $\theta$ on the complete chain, take its Heisenberg representation of $J^1$ and induce to $I$. This is irreducible. Indeed the full intertwining of $\theta$ is $J^1 F[A]^{\times}_{\rm cent} J^1$, here writing $F[A]^{\times}_{\rm cent}$ for the invertible maps commuting with $A$, by [R §7.1, Full groups](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=35). Its intersection with $I$ is $J^1$ by the centralizer term in that group. Thus the irreducibility criterion for induction applies to the Heisenberg representation. Distinct endo-classes give inequivalent inductions, since equivalence would imply intertwining of the simple characters. The representation is trivial on $U^7$ and nontrivial on $U^6$ by (1). It is shift-fixed because the field centralizer contains a translation by one step preserving the chain and simple character, hence the Heisenberg representation. For the staggered quartic take the map interchanging the copies with multiplication by a quartic prime on the return step. Such a translation differs from $\delta$ by an element of $I$. This proves the enumeration. In particular these four staggered representations are auxiliary representations of $I$, not additional torsion-one octic supercuspidals.

### 5.2. A trace formula for the first three digits

Take $H=U^4/U^7$, a normal abelian subgroup of $G$. Its characters are parametrized by $A\in\mathfrak P^{-6}/\mathfrak P^{-3}$ using (1). For a $G$-stable subset $\Omega$ of these characters, the number of shift-fixed irreducibles lying above $\Omega$ equals
$$
 \frac{8}{|G|}\sum_{y\in G\delta}\#\{\chi\in\Omega:\chi^y=\chi\}.       \tag{3}
$$

To prove this, take the functions on the coset $G\delta$ invariant under conjugation by $G$. By the finite group matrix coefficient decomposition each shift-fixed irreducible contributes a line to this space and the others contribute zero, by Schur's lemma applied to the action twisted on one side. Convolve on the left by the central idempotent for $\Omega$ in $\mathbf C[H]$. Its trace on the invariant space counts precisely the required lines. Equivalently, on all functions take the trace after also averaging conjugation by $G$. For fixed $y$ the contributing $g\in G$ satisfy $[g,y]\in H$. By §5.1 with $j=4$ these form eight cosets of $H$ with representatives commuting exactly with $y$. In each write $g=h g_0$ with $g_0$ such a representative. The commutators reduce to $h yh^{-1}y^{-1}$. Averaging $\chi$ or its inverse on these commutators gives one for $\chi^y=\chi$, zero otherwise. The conjugation average contributes the factor $1/|G|$, proving (3).

For the characters nontrivial on $U^6$ and fixed by $y$, the four possible parameters modulo $\mathfrak P^{-3}$ are
$$
 A=y^{-6}+b_1 y^{-5}+b_2 y^{-4},\qquad b_1,b_2\in\{0,1\}.
$$
Indeed one successively subtracts the unique constant initial digits as in §5.1. Define
$$
 \Delta(A)=t^3 A^4-1 \pmod{\mathfrak P^3},\qquad
 E(y)=y^8/t-1.
$$
The first expression is independent of the parameter lift by the four-factor expansion. It transforms by conjugation and has positive shift. At the displayed four parameters
$$
 1+\Delta(A)\equiv (1+E(y))^{-3}\pmod{\mathfrak P^3},
$$
since the fourth power of $1+b_1y+b_2y^2$ is one to that precision. This works in mixed characteristic too, with $v_{\mathfrak A}(2)\ge8$. Thus $\Delta$ and $E$ have the same order through step two.

For uniform $y\in G\delta$ the first digit of $E(y)$ is a constant binary digit, equally often zero and one. Given that it vanishes, the second is also a uniform constant digit. Indeed $E(y)$ commutes with $y$. Varying the degree-$j+1$ digit of $y$ at fixed lower digits adds, at degree $j$ of $E$, the sum of the eight varying binary entries, for $j=1,2$. This is the first variation of the eightfold product, with each entry visited once around the cycle. Each choice has the same number of lifts to the coset. Formula (3) now counts
$$
 \begin{array}{c|ccc}
 \text{shift of }\Delta & 1&2&\ge3\\ \hline
 \text{representations}&16&8&8 .
 \end{array}                                                     \tag{4}
$$

### 5.3. Reading the distances

For a transferred quartic of §2 the symbol of $\Delta$ at shift one vanishes and that at shift two is $b$ times the two-step shift. Indeed on the period-four line the first correction to $t^3\gamma^4$ adds the four second digits, then the staggered transfer doubles the shift. For an octic with $r=1,3$ the approximation satisfies $A-\gamma\in\mathfrak P^{-r}$, so $\Delta$ is unchanged through shift two. This applies to each representative of the weight orbit since $I$ acts trivially on grades.

Conversely a weight with the first digit of $\Delta$ zero in a shift-fixed irreducible can be taken in the displayed form using a suitable $y$. To see existence, apply (3) to its $G$-orbit. In that form $E(y)$ has shift at least two, so one can take
$$
 A\equiv \delta^{-6}\pmod{\mathfrak P^{-4}}
$$
after $I$-conjugation. In detail, choose a chain basis $v,yv,\ldots,y^7v$ with $v$ of exact grade zero. This is an order-unit change, and $y$ is the standard shift modulo terms of degree three because $y^8v=tv\bmod t\mathfrak p^2_{\rm chain}$, where $\mathfrak p^2_{\rm chain}$ denotes the grade-two lattice. Hence the second digit of $A$ is constant $b_1$. A shift-one commutator with $\delta^{-6}$ removes it since cyclic differencing on each parity cycle of length four contains the constant binary vector in its image. The parameter now has the same $U^5$ trace character as the staggered quartic $\delta^{-6}$, giving distance at most $4/8$. This excludes $r=5$ by §4.

Therefore the 16 in the first column of (4) give precisely $r=5$. Of each set of eight in the other columns, two are the staggered quartics in the corresponding $b$ group and six are octics with $r=1,3$. It remains to identify the nearest choices.

## 6. One nearest octic per quartic

Fix any binary quartic class with parameter $\gamma$ as in §2, now repeated on the staggered chain. Write $P_\gamma$ for its monic quartic field polynomial. Perturb $\gamma$ by a pure shift $Z$ of degree $-1$ with digit one at sources zero and one and zero elsewhere. Put $A=\gamma+Z$. I claim this gives a full octic stratum with $r=1$.

Indeed $P_\gamma(A)$ has initial action $\delta^{-19}$. The first variation of the fourth power has shift $-19$, with digit at each position the sum of the four $Z$ digits of that parity, hence one. Two or more perturbations have higher shift. For the lower terms, the coefficient of degree $4-i$ has ground valuation at least $-\lfloor3i/4\rfloor$ by the conjugate-root bound. For $1\le i<4$ this raises the chain shift strictly above that of the corresponding term of degree four, so all their differences have higher shift as well. Since 19 is coprime to eight, the powers of $P_\gamma(A)$ generate a totally ramified octic field by the distinct-grade argument of §2. The commuting element $A$ belongs to that field and generates it. If $X\in\mathfrak A$ has $[A,X]\in\mathfrak A$, then $[P_\gamma(A),X]$ has shift at least $-18$. Thus $X$ has constant initial diagonal. The projection onto a single staggered summand commutes with $A$ to shift $-1$ without having constant diagonal. This proves the critical index assertion, with $\gamma$ the simple approximation.

At this index the defining character recursion gives $H^1(A)=H^1(\gamma)$ and
$$
 \theta_A(1+V)=\theta_\gamma(1+V)\psi(\operatorname{tr}(ZV)).
 \tag{5}
$$
The starting $\theta_\gamma$ can be the transfer of either chosen quartic character with this parameter by [R Lemma 6.9](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=28). Each of the four classes therefore occurs as the unique nearest test label.

For uniqueness, let $A$ now be arbitrary with $r=1$, with approximation $\gamma$ and $Z=A-\gamma$. Write its chain in the same staggered form, using a basis of the two-dimensional space over the quartic field adapted to the chain. The degree-one image of $H^1(\gamma)$ consists precisely of the digits constant on each parity cycle. In fact the two copies give two centralizer directions, mapping one copy to the other with a quartic prime on the wrap. These realize both parity digits, and commuting with the leading $\delta^{-6}$ forces constancy on each parity. All other terms in the strict recursion start in degree four.

The even and odd sums of the degree $-1$ digits of $Z$ are equal. Take a prime $y$ of $F[A]$ and the projection $P$ onto one of the staggered summands. We have
$$
 \operatorname{tr}(P[Z,y])=-\operatorname{tr}(P[\gamma,y])=0
$$
by commutation of $\gamma$ and $P$. On grades the prime translates by one, so the trace residue is the difference of the two sums. They cannot both vanish, since (5) would then identify the full characters and thus their degrees. Consequently both are one. This determines the perturbing character on all of $H^1(\gamma)$, as it only reads the degree-one symbol.

For two octics with the same nearest quartic, conjugate the predecessor characters by an order unit using BK 3.5.11. Every such unit acts trivially on grades in the complete binary chain. Thus the perturbing characters just determined also coincide, so the two full characters are conjugate. This proves uniqueness.

There are therefore four $r=1$ octics, two in each $b$ group. The other four octics in each of the two six-element sets of §5.3 have $r=3$. This completes the table and determines which group of tests gives the smaller values. All arguments use transfer of simple characters and a finite group trace calculation on the split side, independently of the arithmetic comparison in [S6-top](S6-top.md).
