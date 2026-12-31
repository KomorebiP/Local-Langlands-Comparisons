# Pair conductors at Swan two in residue characteristic two

Research proof for review · 30 December 2026

Let $F$ have residue field $k$ of size $q=2^f$. In the [prime-power comparison](Prime-power-test.md) take any rank bound and **Swan bound two**. I claim there is an extension of the first-layer matching preserving rank, Swan, determinant or center, unramified self-twist count and **every unequal-rank pair conductor**. I leave the full epsilon identities and action constraints at the new vertices open. I use [the counts and type inputs](Geometry-route.md) including the arithmetic geometric count in its strict low-depth range.

I work modulo unramified twist and write $t_0$ for the self-twist count, $t$ for a uniformizer. Rank one is fixed. Use the existing [local rank-two theorem](Dyadic.md) on all of rank two. It agrees on the first layer by the Swan-one labels and the uniqueness of depth-zero character comparisons by local converse, and preserves self-twist counts by equivariance. At higher ranks use the previous [Dyadic](Dyadic.md) labels at Swan at most one. The new rows have rank $n=2m$, $m=2^j\ge2$, and level $u=1/m<1$. Their determinants or centers are tame, on the matrix side since the simple character is trivial on $1+\mathfrak p_F$ when the stratum index is less than the period.

For unequal levels the normalized pair Swan is the larger level by [Bushnell–Henniart §5.4](https://arxiv.org/pdf/1510.01528v2#page=24) and the single-break rule. For a new row and a smaller rank the levels can be equal only at **rank $m$ of Swan one**. Write $D_a$ for a rank-$m$ Swan-one entry of label $s=t/[a]$, $a\in k^\times$. They realize exactly the $q-1$ possibilities modulo tame twists by [Dyadic](Dyadic.md), since raising a residue character to $m$ is bijective. Write
$$
 B_a(R)=\operatorname{Sw}(R\otimes D_a^\vee)
$$
and use the analogous pair Swan on the matrix side. The ordinary pair conductor is $2m^2+B_a$. The dual has the same label in residue characteristic two by the duality law for tame twisting elements.

## 1. Arithmetic equal-level calculation

Write $G^x$ for the upper groups and put $v=1/(m+1)$. Each $D_a$ is irreducible on wild inertia and on $G^v$. Its action on $G^x$ for $v<x\le u$ is scalar. In [Wild-route §5](Wild-route.md) the full wild group lasts through upper break $v$ and the center through $u$, by the displayed lower groups. This description persists under change of parameter, unramified extension, tame twist and [length-one transfer](Dyadic.md).

The last scalar characters of $D_a$ on $G^u$ are distinct. Otherwise the Hom representation of two such entries has last break strictly below $u$. If it has no $G^v$ invariants its Swan lies in $[m^2/(m+1),m)$, which contains no integer. If it has invariants, the restrictions to $G^v$ agree by irreducibility. The intertwiner line is Weil stable, hence they differ by a character trivial on $G^v$, necessarily tame by integrality. This forces equal labels.

In any common finite Galois quotient of last break $u$, there are at most $q-1$ nontrivial invariant characters of the last group. Indeed at the last positive lower index $i$, reduction of $(g(\pi)-\pi)/\pi^{i+1}$ for a top-field uniformizer $\pi$ embeds $G_i/G_{i+1}$ into the additive residue field. An arithmetic Frobenius lift acts on this image as $x\mapsto c x^q$ for a fixed nonzero $c$, by changing uniformizer. Its fixed subspace has size at most $q$ by the polynomial equation. The character dual has the same fixed-space size by rank-nullity. Invariance under the whole group only decreases the bound.

For $t_0=1$, $R$ is irreducible on inertia and on wild inertia by the tame cyclic orbit argument and its power-of-two degree. Use a common finite quotient for $R$ and all $D_a$ after unramified normalization. The last group is central in wild inertia since $[G_1,G_i]\subset G_{i+1}=1$ in lower numbering. Its character on $R$ is scalar, nontrivial and invariant, so agrees with exactly one $D_a$.

For this $a$, the representation $R\otimes D_a^\vee$ has break strictly below $u$. It has no $G^v$ invariants. Otherwise the $D_a$-isotypic summand on $G^v$ is Weil stable and exhausts $R$, giving
$$
 R \simeq D_a\otimes \operatorname{Hom}_{G^v}(D_a,R)
$$
by evaluation. The multiplicity space is a genuine two-dimensional Weil representation trivial on $G^v$. Its Swan is below $2/(m+1)<1$, hence zero, contradicting wild irreducibility of $R$. Thus
$$
 B_a(R)\in [2m^2/(m+1),2m),\qquad B_a(R)=2m-1.
$$
For all other labels the last character does not cancel and $B_b(R)=2m$.

**Additional consequence.** The tensor at the matching label is irreducible. For $x>v$ the restriction of $D_a$ to $G^x$ is scalar with invariant character. The corresponding weight space in $R$ is Weil stable, so it is zero or all of $R$. Thus the tensor has just one break, $(2m-1)/(2m^2)$. This fraction is reduced. Integrality of the Swan of each constituent forces dimension divisible by $2m^2$.

For $t_0=2$ write $R=\operatorname{Ind}_{E/F}A$ for $E/F$ unramified quadratic. The inducing entry has rank $m$ and Swan one. The restriction of $D_a$ has the same label over $E$ by unramified base change (use the explicit equal-characteristic construction and then the length-one equivalence, or identify the labels by the last characters). For clarity one may label the $q-1$ descended classes over $E$ by their actual restrictions, independently of the upstairs uniformizer. For the other labels the last scalar does not cancel. If $A$ is a tame twist of the restriction, the tensor upstairs has the wild action of $\operatorname{End}D_a$. Its invariant line contributes zero and the other $m^2-1$ dimensions have break $v$, giving Swan $m-1$. Unramified induction doubles the Swan. Thus $B_a=2m-2$ in this case and $B_a=2m$ otherwise.

## 2. Matrix equal-level calculation

Use [Orientation §§2–3](Orientation.md) and write $\Phi_\Theta$ for the structure function. The rank-$m$ endo-classes of level $1/m$ are indexed by the $q-1$ affine labels. Indeed the affine characters on the same complete chain are conjugate for a common endo-class by [Bushnell–Henniart §5.1](https://arxiv.org/pdf/1510.01528v2#page=22). Such a conjugation normalizes $I^+$ and hence its radical $I^+-1$, so it preserves the chain up to translation. Rotation and diagonal rescaling preserve the product of the residue coefficients. The affine models exhaust by classification. These classes have structure function
$$
 (m-1)/m^2 + x/m\quad(0\le x\le 1/m)
$$
by the initial slope and agreement with the identity from $1/m$ on. Distinct ones have distance $1/m$, since the pair Swan $m-1+mx$ at positive distance $x\le1/m$ is an integer.

If $t_0=1$ the degree and ramification index are $2m$ and the full stratum index is two. The parameter is nonminimal since $\gcd(2,2m)>1$. The critical integer is therefore one, and the first smaller approximation has the same level $1/m$. Its degree is a proper divisor of $2m$ and its ramification index is divisible by $m$, so both are $m$. Its label is unique. The distance to this class is $1/(2m)$ by [Orientation §2](Orientation.md), and to all other test classes $1/m$ by ultrametricity. Using agreement of the two structure functions at the distance gives
$$
 2m^2\left(\frac{m-1}{m^2}+\frac1{2m^2}\right)=2m-1
$$
at the matching label and $2m$ elsewhere.

If $t_0=2$, the ramification index is $m$ and the degree $m$ or $2m$. The stratum index in the full-degree realization is one. In degree $m$ the class agrees with one test and yields $2m-2$ there and $2m$ elsewhere. In degree $2m$ the initial slope $1/(2m)$ persists until $1/m$. It cannot agree with the test slope on an earlier open interval, so every distance is $1/m$ and all values are $2m$.

## 3. Counting the fibers

Here I justify availability of a simultaneous bijection **for conductors**. This uses [Geometry-route §1](Geometry-route.md), including its use of Dotto's parametrization and [Henniart 1.3 and §5.1](https://www.numdam.org/article/ASENS_1988_4_21_4_497_0.pdf#page=3). The strict bound $1/m<v_F(2)$ in mixed characteristic holds since $m\ge2$. No high-depth mixed-characteristic count is used. The counts below are of inertial classes before fixing the determinant on units.

| $t_0$ | test pattern | count on each side |
|---|---|---|
| $1$ | $2m-1$ at a specified $a$, $2m$ elsewhere | $(q-1)^2$ |
| $2$ | $2m-2$ at a specified $a$, $2m$ elsewhere | $(q^2-q)/2$ |
| $2$ | constant $2m$ | $(q^2-q)(q^2-1)/2$ |

For $t_0=2$ the total count on either side is $((q^2-1)^2-(q-1)^2)/2$ by unramified orbit counting. Over each descended label on the arithmetic side the inducing class can be twisted by each of the $q^2-1$ residue characters upstairs. Of these $q-1$ are Frobenius fixed and the others give orbits of length two, since the rank $m$ is prime to $q^2-1$. On the matrix side degree $m$ and multiplicity two require the regular characters of $k_2^\times$ up to Frobenius, giving the same number per label. Subtract to obtain the last row.

For $t_0=1$ the total is $(q-1)^3$ by formula (1) there. On the arithmetic side the counts are uniform in the cancelling label. Over $k((t))$, scaling $t$ by $k^\times$ permutes the $D_a$ labels transitively and transports the entire calculation. Length-one transfer preserves restrictions of the tensor calculations to upper groups, so uniformity persists in mixed characteristic.

For the matrix side here are details making uniformity independent of a field automorphism in mixed characteristic. Use the division algebra $D$ of invariant $1/(2m)$ as in [Geometry-route §§1.1–1.2](Geometry-route.md), with $\Pi^{2m}=t$ and residue field $k_{2m}$. In the torsion-one count on $D^\times$ at grade **exactly two**, the contributing totally ramified endo-classes have degree $2m$ or $m$, since their level is $1/m$. Each contributes $q-1$ choices. For each class choose the same field parameter $\beta$ in a realization in $D$ as in a full-degree split realization. On $U_D^2/U_D^3$ the simple character reads
$$
 1+X\longmapsto\psi(\operatorname{Trd}(\beta X)),\qquad v_D(\beta)=-2.
$$
Here the additive character has conductor ideal $\mathfrak p_F$ and induces the absolute trace sign as in Dyadic. For $X\equiv x\Pi^2$ the functional reads $\Psi(\operatorname{Tr}_{k_{2m}/k}(c\sigma^{-2}x))$ with $\sigma$ the action of $\Pi$. Clifford theory gives one unit-conjugacy orbit of weights on the last digit. This is the last-digit formula for a simple character. For $\beta\equiv c\Pi^{-2}$ to leading order the residue functional determines $c\in k_{2m}^\times$ by nondegeneracy of the residue trace. The invariant
$$
 \overline{t\beta^m} = N_{k_{2m}/k_2}(c)
$$
is unchanged under unit conjugation. It belongs to $k^\times$ since the parameter field is totally ramified. In degree $m$ it is exactly the affine label, by the leading term of the inverse rotation. In degree $2m$ it is the label of the approximation in §2. Indeed in the split realization the approximation $\gamma$ satisfies $\beta-\gamma\in\mathfrak P^{-1}$ for the lattice-chain radical $\mathfrak P$ of period $2m$. Then $t(\beta^m-\gamma^m)\in\mathfrak P$ by telescoping the powers. Both leading unit residues are scalar by total ramification.

The truncated ring $O_D/\mathfrak p_D^3$ is the skew polynomial ring on $\Pi$ over $k_{2m}$ modulo $\Pi^3$, since $2m\ge4$. For $b\in k^\times$ the substitution $\Pi\mapsto b\Pi$ defines an automorphism commuting with conjugation by $\Pi$. It permutes the $\Pi$-fixed irreducible unit-group classes of exact grade two. Pullback multiplies the leading functional by $b^2$ and its norm by $b^{2m}$. These last scalars exhaust $k^\times$. Thus the combined count is uniform. The degree-$m$ contribution is already $q-1$ per label. Removing it leaves uniform counts in degree $2m$, which give the desired split counts by the torsion-one argument of Geometry-route §1.2.

Finally tame twists preserve every pattern and act transitively on unit determinants or centers since raising to $2m$ is invertible on the residue characters. Thus divide each count by $q-1$ for a prescribed unit character. A bijection inside each such part extends over unramified twists because the torsion counts coincide. The only equal-level tests involve old rows, so these independent choices preserve all the required conductors simultaneously.

## 4. What remains at this bound

For example at $q=2$ and rank four there is one new inertial class with $t_0=1$ and four with $t_0=2$. Their ordinary pair conductors against a rank-two Swan-one test are respectively $11$ once, $10$ once and $12$ three times. The first class has four normalized lifts and the other four have two each. The rank-two test on the first class has odd conductor and hence fixes its remaining scalar **if** its required epsilon ratio lies in $\mu_4$. On a torsion-two class the standard conductor is six and $6/2=3$ is already odd. At the level of conductors this leaves the three classes with identical conductor patterns to align, and the nontrivial compatibility of all phase ratios. [Standard §3](Standard.md) separates the three by a standard root invariant. None of the fiber counts asserts that arbitrary permutations in the fibers preserve local constants.
