# Detecting the last wild character by tame twists

30 December 2026 · Local argument for review

I give an arithmetic criterion which applies at arbitrarily large levels. Its use here is at level $3/4$ in ranks four and eight. It detects exactly when the pair Swan first falls below the bound from the common level. It leaves the size of the fall and the epsilon value to further calculation.

## 1. The criterion

Let $F$ have finite residue field $k$ of characteristic two, $q=|k|$. Fix $t$ and the additive character of conductor ideal $\mathfrak p$ with absolute trace sign on the residue field. For an irreducible complex Weil representation $V$ of positive break $b$ and dimension $d$ a power of two, define $h(V)\in k^\times$ by
$$
 \theta(h(V))^d=W(V\theta)/W(V)
       \qquad(\theta\ \text{tame},\ \theta(t)=1).                    \tag{1}
$$
This is unambiguous by [Deligne–Henniart 4.2, 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=20) and invertibility of $d$ modulo $q-1$. Twisting $V$ by a tame or unramified character leaves $h$ unchanged, by applying the tame formula successively.

**Claim.** Among representations as above on which the upper group at $b$ acts by a scalar, for any fixed $b$ the value $h$ is a complete label of that scalar character. In particular for two such representations $V,T$ of respective dimensions $d,m$,
$$
 \operatorname{Sw}(V\otimes T^\vee)<dm b
     \quad\Longleftrightarrow\quad h(V)=h(T).                       \tag{2}
$$
In residue characteristic two the inverse last character equals itself, so the same test works with $T$ in place of $T^\vee$. Wild irreducibility is sufficient for the scalar hypothesis by the lower group commutator bound. In particular an inertia-irreducible representation of power-of-two degree has this property, since the tame-inertia orbit size is odd and the stabilizer quotient is cyclic.

### Equal last characters imply equal labels

Write $r_V(\theta)=W(V\theta)/W(V)$. If $D$ is any representation all of whose breaks are strictly smaller than $b$, then
$$
 r_{V\otimes D}(\theta)=r_V(\theta)^{\dim D}.                       \tag{3}
$$
Indeed apply DH 4.2 to $D-\dim D$ against $V$ and $V\theta$. Their twisting elements agree modulo principal units by the tame formula against arbitrary tame characters, including unramified ones. For clarity if $\det D$ is wild the ratio of its values on these representatives still has two-power order. The discrepancy in (3) consequently has two-power order. It also has order dividing $q-1$ by DH 4.6 against $\theta$, so it is one. This step needs no determinant restriction on $D$.

Suppose the last characters agree. Apply (3) to the same triple tensor written in two ways,
$$
 V\otimes\operatorname{End}T=(V\otimes T^\vee)\otimes T .
$$
The two auxiliary representations $\operatorname{End}T$ and $V\otimes T^\vee$ have strictly smaller breaks. Thus $r_V^{m^2}=r_T^{dm}$. By (1) the characters evaluate equally on $h(V)^{dm^2}$ and $h(T)^{dm^2}$. This proves equality of labels.

### Every possible label occurs at the fixed break

Write $b=w/n$ in lowest terms. Then $n$ is a power of two by Swan integrality. I construct $q-1$ scalar examples of dimension $n$. For $n=1$ choose characters with all nonzero final digits, using the Tate formula for their tame twists. For $w=1$ and $n>1$ take the Swan-one entries with all twisting elements $t/[a]$ of [Dyadic](Dyadic.md).

For $n>1,w>1$ take the totally ramified field
$$
 L=F(u),\qquad u^n=t(1+u).
$$
Its sole positive permutation break is $1/(n-1)$. Indeed after dividing the root differences by a fixed $(n-1)$st root of $t$, the equation for the nonzero differences reduces to $Z^{n-1}=1$. The intermediate binomial coefficients are even, and the derivative at $u$ has valuation $n$ in $L$. The splitting field is therefore tame over $L$ with inertia index $n-1$ over $L$, forced by the valuation of the differences. This gives regular wild action on the $n$ letters, transitivity of the stabilizer on the other $n-1$, and the stated break by the conductor-discriminant formula. For $n=2$ the same argument uses the nontrivial quadratic permutation.

Here $b>1/(n-1)$, also when $n=2$ since $w$ is then odd. The upper index change takes $b$ to $nb-1=w-1$. Induce a line of break $w-1$ on $L$. All constituents have break $b$, since the group at $b$ fixes all cosets and sees a nontrivial line on each. Swan integrality forces irreducibility and coprimality forces inertia irreducibility. Thus the last character is scalar.

The trace additive character on $L$ has conductor ideal $O_L$ by the different. Prescribe the inducing character's final digit on $1+u^{w-1}O_L$ using $\psi_L(C\,\cdot)$ on increments, with $C=[a]u^{-w}$ for any $a\in k^\times$. Extend this character to $L^\times$. Averaging the Tate sum over the last digit at argument $C$ forces the surviving units to have residue one. Hence twisting the induction by $\theta$ multiplies its root by $\theta(N_{L/F} C^{-1})$, by induction and cancellation of the same induction constant. The normalized residue of the norm varies by $a^{-n}$, giving all $q-1$ labels.

In a common finite quotient of last break $b$, at most $q-1$ nonzero invariant characters of the last group occur, by the Frobenius argument of [Second-layer §1](Second-layer.md). Use finite-image lifts by unramified twist, including both the examples and the representations to be tested. The examples already have $q-1$ different characters by the forward implication. Equality of labels therefore forces equality of last characters. Cancellation on the last group is equivalent to strict decrease of the pair Swan, proving (2).

For parameters with several inertia constituents of power-of-two total degree, one can first pass to a common unramified splitting field. Apply the test to every pair of inertia constituents there. A strict decrease in the total occurs if at least one pair cancels. The additive character must be the common trace pullback. This procedure uses tame ratios over that field.

## 2. The leading quartic count over four residue elements

Let $F$ now have exactly two residue elements and $E/F$ be unramified quadratic, with residue field $k=\mathbf F_4$. I need the rank-four Swan-three count **at each label** over $E$. There are 144 inertial families by [Geometry-route (1)](Geometry-route.md). Each is irreducible on wild inertia by coprimality. I use [Ueda Q, Theorem I.1](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf#page=5) over $E$ for the rank-four correspondence with character tests. It suffices to count the three tame twist ratios on the split side.

Use a prime $\pi$ of a quartic given by
$$
 \pi^4=t(1+[a]\pi+\pi^3),\quad B=[c]\pi^{-3},
 \qquad a\in k,\ c\in k^\times .
$$
The bracket denotes multiplicative lift, also at zero. Use the minimal odd-index type of [S5-matrix §2](S5-matrix.md) in rank four at index three. On the chain radical $\mathfrak P$ the strict character is $\psi_E(\operatorname{tr}(BZ))$ for increments $Z\in\mathfrak P^2$. Extend to the multiplicative field and $1+\mathfrak P^2$. There are four choices on the first principal digit since its additive quotient has order four, and three choices on the residue units. The value on a field prime runs through the unramified twists.

Here are details of the distinctness check. Intertwining on the strict groups forces intersection of the conjugate cosets $B+\mathfrak P^{-1}$ by trace duality. Every common element translates the chains by $-3$ and hence recovers them up to translation as in [S5-matrix §3](S5-matrix.md). For the coefficients $c_j$ of the characteristic polynomial in descending order, such a perturbation changes $c_j$ by valuation at least $\lceil(2-3j)/4\rceil$. Thus $\overline{t^3c_4}=c^4$ and $\overline{t^2c_3}=c^3a$ are invariants, using $\operatorname{tr}(\pi^3)=t^3+3[a]t$. They recover $c,a$. For the same field and parameter, after a field translation the intertwiner fixes the chain. On the graded lines it must commute with the cyclic shift by three, so it acts by the same multiplier everywhere. Remove a lifted residue scalar. Its shift-one symbol must then commute with the leading parameter by the strict intersection bound, so is a multiple of the prime symbol. Remove a field principal unit to reach $1+\mathfrak P^2$. Thus the entire intertwiner belongs to the inducing group and forces equality on field units.

The $3\cdot4\cdot4\cdot3=144$ families exhaust the count. For the standard factor the Fourier support on the strict group is $B+\mathfrak P^{-1}=B(1+\mathfrak P^2)$. The quotient on twisting by a tame $\theta$ is $\theta(\det B^{-1})$ by the strict integral as in S5-matrix §2. Thus $h=c^{-1}$ from (1), since the leading coefficient of $t^3\det B$ is $c^4$. In particular exactly 48 families have each label. At fixed $c$ these give sixteen endo-classes, each with three tame choices. Indeed for the full totally ramified minimal simple character it is the first principal digit that extends the strict character to the simple character. The residue character only changes the extension to the full type. The same intertwining argument distinguishes all sixteen simple characters up to conjugacy, using intertwining implies conjugacy in the common realization as in [Orientation §2](Orientation.md).

## 3. First split at rank eight and Swan six

There are $28$ torsion-one and $70$ torsion-two inertial families by the counts in [Binary-five §4](Binary-five.md). For a quartic Swan-three test $Y$ the arithmetic pair Swan is bounded by 24. Its last character is invariant and is the unique nontrivial invariant character at $3/4$ over the binary field. Every torsion-one row also has that character, by wild irreducibility and the invariant-character bound. Thus all 28 drop strictly below 24 for all four tests.

For torsion two write the parameter as unramified induction of a quartic $A$ over $E$ of Swan three with inertial orbit of size two. Restriction of each ground test to $E$ still has irreducible inertia and has $h=1$ by Frobenius invariance. The four Frobenius-fixed families over $E$ are exactly these four by the extension of a stable inertia constituent to the Weil group, unique up to unramified twist. Frobenius squares the residue label. Thus $(48-4)/2=22$ orbits have $h=1$ and $48$ orbits have the conjugate labels different from one.

By (2) and unramified induction, all 22 of the first kind give pair Swan strictly below 24 against all four tests. All 48 of the second kind give exactly 24 against all four tests. Hence **50 of 98** families have a strict drop. Counting centered lifts gives $28\cdot8+22\cdot4=312$ with a drop and $48\cdot4=192$ with no drop. These counts use only the lower comparisons and the strict low-level arithmetic count. The remaining questions at this stage include the size of each drop and the pair roots.
