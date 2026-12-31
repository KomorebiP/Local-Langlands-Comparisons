# The first wild layer in residue characteristic two

Research proof for review · 30 December 2026. I extend the mechanism of [Wild-route](Wild-route.md) and [Binary transfer](Binary-transfer.md) to arbitrary finite residue fields of characteristic two. I keep the second note because its rank-two norm argument avoids a rank-two correspondence input for residue size two.

**Claim.** For every nonarchimedean local field $F$ with residue field $k=\mathbf F_q$, $q=2^f$, and every $N$, the [finite matching condition](Swan-bound.md) $C_F(N,1)$ holds. The choices at different $N$ are compatible. Comparisons against rank-one tests actually hold at arbitrary conductor. This is relative to the named local results below, including the existing rank-two theorem for a boundary comparison in mixed characteristic. I do not use an assumed local correspondence in general rank.

Write $t$ for a uniformizer and take $\psi$ of conductor ideal $tO$, with residue character $\Psi(x)=(-1)^{\operatorname{Tr}_{k/\mathbf F_2}x}$. In equal characteristic use the constant-coefficient character. Let $W$ denote the central epsilon value. For a positive-break irreducible $V$ of Swan one, write $s_V\in F^\times/(1+\mathfrak p)$ for the element determined by
$$
 W(V\theta)/W(V)=\theta(s_V)\quad\text{for every tame character }\theta.
$$
This element exists by [Deligne–Henniart §§4.2, 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) and has valuation one. All determinants and centers can be normalized at $t$. For actual representatives unramified twists change $W(V)$ by the value of the twist at $t$.

## 1. Matrix labels and pair values

For Swan one in rank $d>1$ use [Bushnell–Henniart, §§2.1–2.2](https://arxiv.org/pdf/1302.4304#page=5) with upper affine coefficients one and lower-left coefficient $\alpha\in k^\times$. Use multiplicative lifts where needed. The character on $I^+$ reads the sum of upper adjacent entries and the bottom-left entry divided by $s=t/\alpha$. Here $I^+$ is upper unitriangular modulo the uniformizer. The rotation $\Phi_d$ has ones on the superdiagonal and $s$ at bottom left. With center $\omega$ tame, its value $z$ satisfies $z^d=\omega(s)$. There are $d(q-1)$ choices at fixed center, with $q-1$ distinct inertial choices. I use only the matrix classification before §2.3 of that paper.

For ranks $n\ge2r$, with a wild entry of rank greater than one designated by $X$ and a tame one by $T$, the mixed matrix formulas are
$$
 W(X_n\times T_r)=z_n^r\omega_{T_r}(s_n),\qquad
 W(T_n\times X_r)=z_r^n\omega_{T_n}(s_r).
$$
For $r>1$ the wild pair formula is
$$
 W(X_n\times X_r)=z_r^n\omega_{X_n}(s_r). \tag{1}
$$
The levels determine the exponents as in [Wild-route §3](Wild-route.md). The first formula for the trivial test identifies $z_n$ as the standard root and the formula for arbitrary tame characters identifies $s_n$ as the twisting element. For a wild rank-one test use [Character twists](Character-twists.md), retaining its exceptional factor when $n=2$.

Here are the changes in the integral argument needed for nonbinary residue. The smaller function always uses the inverse additive character. Unipotent changes of representatives cancel on the two factors before taking residues. On integral arguments the two additive signs agree, including in mixed characteristic. For a compact scalar times $I^+$ the scalar is read from any diagonal residue. For a tame Bessel coefficient the first-column fact of [Character twists §2](Character-twists.md) also holds for the last row, by inverse transpose followed by reversal. In particular a nonzero coefficient on a block with last row the last standard row forces the compact reduction to be upper unitriangular.

* For the first mixed formula replace the uniformizer in [Wild-route §3.1](Wild-route.md) by $s_n$. The last row in the denominator forces the scalar residue to be one. In the dual shell write $A=s_n k$ modulo the upper group. The identity block of $\Phi_n^r M^{-1}$ forces scalar residue one, so $k\in I_r^+$ and the rectangular variables are integral. The two upper signs cancel and the first column of the rectangle vanishes. The factors left are the rotation value $z_n^r$ and $\omega_{T_r}(s_n)$.
* When the small entry is wild and $r>1$, take the translation with entry $s_r^{-1}$. In the denominator, after fixing determinant valuation zero by the last row, write $g$ as an upper unipotent times a scalar unit times an $I_r^+$ element by the small support. The large entry forces that scalar residue to be one, by the last-row fact for tame entries and by the Iwahori condition for the other entries. The extra integral sign cancels the small bottom-left character.
* In the dual shell write $A=z\Phi_r^n k$, $k\in I_r^+$, $z$ a scalar unit. Divide the large matrix $M$ by $s_r$, contributing $\omega_{\rm large}(s_r)$. Its inverse has first column reducing to $e_1$. Thus the required membership is $I_n^+ U_n$, including for a tame larger entry. Perform the signed elimination of [Binary transfer §2](Binary-transfer.md) with $\varpi=s_r$. Each pivot vector has first residue **one**, other entries in the maximal ideal. The final block is $z^{-1}B_b k^{-1}\Phi_r^{-b}$ for $b=n-r$. Since $B_b$ is a product of the $\Phi_r L_j$ with $L_j\in I_r^+$, this block forces $\bar z=1$. Conversely every permitted sequence of pivots and $k$ with $\bar z=1$ gives support. The only potential dependence on $s_n$ is the bottom-left term of the larger affine character. It vanishes since $b\ge r>1$. The adjacent entries cancel as in [Wild-route §3.2](Wild-route.md), because the minus signs disappear in the residue field and the pivots have residue one. The smaller rotation contributes $z_r^n$. All central signs at $-1$ here are tame and trivial. Nonempty open support and unitarity finish the calculation as there.

## 2. Arithmetic labels in equal characteristic

First let $F=k((t))$. Write $d=mh>1$ with $m$ odd, $h=2^j$. For $s=t/\alpha$ take $K=k((u))$ with $u^m=s$. The trace character on $K$ reads the constant coefficient by the absolute trace since $m$ is odd. Use the following $V_h$ on $K$.

* If $h>1$ restrict the symplectic binary construction of [Wild-route §5](Wild-route.md), in the variable $u$, to the unramified extension with residue field $k$. Restriction to inertia remains irreducible. It has Swan conductor one and determinant one. It has $W_K(V_h)=\pm1$ by symplectic duality. Its tame twisting element equals $u$ modulo principal units. In fact the representation and additive character are preserved by the coefficient automorphism squaring constants and fixing $u$. This fixes the leading unit of the twisting element, hence that unit is one.
* If $h=1$ take $\alpha_0$ quadratic, trivial on $u$ and constants, with $\alpha_0(1+ux)=\Psi(\bar x)$. Its standard root is one by the single surviving residue in Tate's sum and its tame twisting element is $u$. Its restriction to $F^\times$ is trivial since now $m>1$.

Use
$$
 R=\operatorname{Ind}_{K/F}(V_h\xi)
$$
where $\xi$ is any tame character of $K^\times$. The wild constituents on the $m$ cosets are distinct. The proof in [Wild-route §5](Wild-route.md) compares the Artin–Schreier lines and then the central signs over algebraically closed constants and is unchanged by enlarging $k$. The tame twist is trivial on wild inertia. Thus restriction to inertia is irreducible. Tame induction gives Swan one. Norm compatibility gives $s_R=N_{K/F}u=s$ modulo principal units by testing tame twists.

Let $\delta$ be the determinant of the permutation representation of $K/F$, an unramified sign since $m$ is odd. Its induction constant is $\delta(t)$. Indeed the permutation representation minus its determinant and $m-1$ trivial copies is real virtual of dimension zero and determinant one. Use [Deligne (1.5)](https://publications.ias.edu/sites/default/files/Number26.pdf#page=3) in field characteristic two, then the unramified formula. Therefore
$$
 W_F(R)=\delta(t)^h W_K(V_h)\xi(u),\qquad
 \det R=\delta^h\,\xi^h|_{F^\times},\qquad W_F(R)^d=(\det R)(s). \tag{2}
$$
The last identity uses $u^m=s$ and either $h$ even or $h=1$ with $m$ odd. Raising to $h$ is bijective on the character group of $k^\times$. Hence for a specified tame determinant, $s$ and allowed root in (2) there is a choice of $\xi$. The determinant and $s$ separate the inertial choices. The root fixes the unramified completion since the exponent is one.

### 2.1. Exhaustion without an arithmetic counting theorem

I give the extra counting argument because constructing the entries in (2) does not prove exhaustion. An irreducible of Swan one is irreducible on inertia and induced from its wild stabilizer as in [Wild-route §4](Wild-route.md). The fixed field is totally tamely ramified of degree $m$ with the same residue field. Over any such field the inducing representation has dimension $h$, is irreducible on wild inertia and has Swan one.

For $h>1$ the primitivity, elementary abelian projective wild image and tame action arguments of that section still apply. The point concerning rationality is that $q$ is a power of two. Frobenius preserves each $\mathbf F_2$-isotypic part for tame inertia. Thus the odd tame image has order $h+1$ with the same single irreducible action. Over algebraically closed constants, fix $v^{h+1}=u$. The projective wild kernel comes from a coefficient line $c\mathbf F_{h^2}$ of simple poles in $1/v$. In translation coordinates use
$$
 y^{h^2}+y=c/v.
$$
Indeed the trace polynomials of multiples of $y$ give exactly the Artin–Schreier classes of that line. The commutator is
$$
 (x,y_0)\longmapsto (-1)^{\operatorname{Tr}_{\mathbf F_{h^2}/\mathbf F_2}(C x y_0^h)}
 \quad(C\in\mathbf F_h^\times).
$$
The line is stable under $q$-power Frobenius, so $b=c^{q-1}$ belongs to $\mathbf F_{h^2}^\times$. A Frobenius lift fixing $v$ takes $y$ to $by$ up to translation. Its action on translations is $x\mapsto x^q/b$. Invariance of the pairing is therefore $C/b^{h+1}=C^q$. The product $C c^{h+1}$ belongs to $k^\times$. Replacing $c$ by $ac$ for $a\in\mathbf F_{h^2}^\times$ rescales the translations by $a$ and $C$ by $a^{-(h+1)}$. Conversely if two products agree, the ratio of the two $c$'s has $(h+1)$-st power in $\mathbf F_h^\times$, hence belongs to $\mathbf F_{h^2}^\times$. The product consequently gives at most $q-1$ projective possibilities.

For fixed kernel and pairing the uniqueness-of-lift proof of [Wild-route §4](Wild-route.md) gives agreement up to a character of break at most $1/h$, hence a tame character. There are at most $(q-1)^2$ inducing inertial classes. For $h=1$ the same count is immediate from the last nontrivial unit digit and the tame units. In both cases all classes on the inducing field have twisting element of valuation one.

Finally there are $g=\gcd(m,q-1)$ isomorphism classes of these inducing fields. A uniformizer can be adjusted by a principal unit to satisfy $u^m=at$ with $a\in k^\times$, and two such fields are isomorphic exactly when the ratio of the $a$'s is an $m$-th power in $k^\times$, by reduction and Hensel lifting. Each field has $g$ automorphisms. They act freely on the inducing inertial classes. Indeed the twisting element for the trace character is natural under field automorphisms and unchanged by unramified twist by the shift formula. A nontrivial automorphism multiplies every element of valuation one by a nontrivial root of unity modulo principal units. Conjugates have isomorphic inductions and unramified twists extend across a totally ramified extension. Thus the total number of inertial classes is at most $g(q-1)^2/g=(q-1)^2$. Equation (2) attains this bound. This also supplies a construction inverse to the label test.

## 3. Arithmetic comparisons in equal characteristic

For a tame factor $T$ against a wild factor $R$, apply [Deligne–Henniart 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) to $T-\dim T$ against $R$. For two wild factors of ranks $n>2r$ apply it to $R_n-n$ against $R_r$. This proves the required values, since $1/n<1/(2r)$ in the latter case. For positive unequal breaks the tensor has the larger break alone. This follows on restricting to the last nontrivial ramification group of the deeper factor. It gives the exponents of §1, namely the dimension of the shallower factor, for the conductor ideal $\mathfrak p$ convention.

### 3.1. The case $n=2r$

Start with $\xi=1$ on each inducing field, with no normalization required yet. If $r$ is even both factors are symplectic. Their tensor is real orthogonal of determinant one. [Deligne (1.5)](https://publications.ias.edu/sites/default/files/Number26.pdf#page=3) applied to the tensor minus $nr$ trivial copies gives root one in field characteristic two. This agrees with $W(R_r)^n\det R_n(s_r)$ by (2).

For $r>1$ odd write $u^r=s_n$, $v^r=s_r$, and $K=F(u)$, $L=F(v)$. The two entries are induced from the binary quaternion representation $D$ over $K$ (extended on constants) and the quadratic line over $L$. Restrict the latter induction to $K$. Mackey summands are indexed by $q$-power orbits on the roots $\zeta$ of
$$
 \zeta^r=s_r/s_n\in k^\times .
$$
The corresponding compositum is $K(\zeta)$ since $v=\zeta u$, and is unramified over $K$. On its residue field the pulled-back quadratic line has last-digit coefficient $\zeta^{-1}$ in the variable $u$, by linearizing the unramified norm. It is trivial on constants. The outer induction constant is raised to $2r$ and the inner unramified ones to two, so all drop out. [Wild-route §6.1](Wild-route.md) gives the sign for each orbit as the absolute trace sign of $\zeta$. The product is
$$
 (-1)^{\operatorname{Tr}_{k/\mathbf F_2}(\sum_\zeta\zeta)}=1
$$
since the roots sum to zero. This again gives (1), since $\det R_n=1$ and $W(R_r)=\pm1$.

For $r=1$ let the test have last-digit coefficient $a\ne0$ in $t$, and be trivial on constants and $t$. It is quadratic, with root one and twisting element $s_1=t/a$. In $u=t/\alpha_n$ its coefficient is $a/\alpha_n$. By the same quaternion calculation the tensor root is $\Psi(\alpha_n/a)$, precisely the exceptional factor of [Character twists (1)](Character-twists.md).

### 3.2. Varying the inducing characters

For $n=2r$ define
$$
 Q=\frac{W(R_n\otimes R_r)}{W(R_r)^n\det R_n(s_r)}.
$$
Here $R_1$ denotes the wild line when applicable. Two facts force $Q$ to stay unchanged under the tame choices.

1. By [Deligne–Henniart 4.2(i), (iii) and 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=20), $Q$ is a root of unity of order a power of two. Use the virtual representation $R_n-n$ against $R_r$. The required strict comparison is now only $1/n<1/r$. The determinant is tame and the element of 4.2 agrees with $s_r$ modulo principal units.
2. Choose first the inducing characters with value one on the chosen uniformizers. These have odd order. Under such changes the ratio of the new $Q$ to the original $Q$ has odd order. Indeed decompose the tensor by the double cosets of the two inducing subgroups. In each compositum the two restricted inducing representations have distinct positive breaks, equal to $1/n$ and $1/r$ multiplied by the ramification index of the compositum over $F$, by tame base change. Their tensor has no tame constituent. Changing the inducing characters twists each such tensor by a tame character of odd order. Apply 4.6 to this character minus one against that tensor, over the compositum. The ratio is a value of an odd-order character. Induction constants cancel since dimensions stay fixed. The same odd-order property for the denominator follows from (2) and the fixed twisting element, or directly from 4.6 for the line.

The two facts give ratio one. Unramified changes preserve $Q$ by the exponents $1$ for $R_r$ and $n$ for the tensor, and $v_F(s_r)=1$. They account for all remaining inducing choices by total ramification. This proves the full boundary comparison with arbitrary tame centers, including the exceptional character sign. Importantly this argument requires no $n$-th root of a specified residue character on the base field.

## 4. Mixed characteristic and the choice of uniformizer

Let $F$ have characteristic zero and residue field $k$. Use the length-one equivalence with $k((t))$ as in [Binary transfer §1](Binary-transfer.md), by [Česnavičius–Imai §§2.1–2.11](https://arxiv.org/pdf/1504.02546#page=3). Compare additive characters of conductor ideal $\mathfrak p$ inducing the same character on $k$. All irreducibles of interest of rank $d>1$ have break $<1$, and the comparison applies to all their tensors and all their tame twists. It preserves conductors and root numbers. It also preserves all unramified characters by the choice of Frobenius.

Here is a way to avoid assuming a convention for the image of a chosen uniformizer in tame class field theory. A tame line $\theta$ and its transfer $\theta'$ have the same residue character. Indeed compare their roots first at $\psi$ and then after scaling by matching lifts of any $c\in k^\times$ on the two sides. Both comparisons hold by the residue character condition. The change law for the root gives $\theta(c)=\theta'(c)$. For an initial uniformizer $\varpi$ of $F$ the ratio $\theta'(\varpi)/\theta(t)$ is multiplicative in $\theta$ and trivial on unramified characters. It therefore equals $\theta(c_0)$ for some fixed $c_0\in k^\times$ by finite duality. Use $t'=\varpi/[c_0]$ for the computation in $F$. Now all tame characters, in particular the determinants in ranks greater than one, have matching values at $t,t'$. It suffices to compare finite-order tame probes and normalized finite-image rows before extending by unramified shifts. Testing by these characters identifies the twisting elements $t/\alpha$ with $t'/[\alpha]$ modulo principal units. Equation (2), including exhaustiveness and uniqueness of the labels, carries over with this convention.

Match the wild rows of rank greater than one by the three data
$$
 \big(\det R,\ s_R,\ W(R)\big)
 \longleftrightarrow
 \big(\omega,\ t'/[\alpha],\ z\big).
$$
They have the values required in §1. In particular the mixed-characteristic matrix computation used only the residue signs after the cancellation of opposite Whittaker characters. For tame rows use [Ueda, Proposition 21.5](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=157) separately, including tame against tame. For a pair with one wild and one tame row the arithmetic calculation uses only the tame determinant, so no individual comparison of transferred higher-dimensional Green labels is necessary.

### 4.1. The excluded break

A wild test character of conductor two has break one. Length-one transfer says nothing about this line. For any wild test character of conductor $h+1$, $h\ge1$, the argument of [Character twists §4](Character-twists.md) applies unless the large rank is two, its Swan conductor is one and $h=1$. This also proves the claimed extension to arbitrary character conductors.

For the exception I can use [Binary transfer §4](Binary-transfer.md) directly if $q=2$. For arbitrary $q$ I use the **existing local rank-two theorem** of Bushnell–Henniart, §§33.4, 50.3, 52.1, with the local replacements described by [Ueda, §18, pp. 95–96](https://arxiv.org/pdf/2612.08157v4#page=95). I use precisely the match preserving determinant and standard epsilon factors under character twists. Its matrix partner has the prescribed center, Swan one by the standard exponent, rotation value $z$ by the standard root, and lower-left coefficient fixed by the ratios for tame characters. Those labels determine a unique matrix class by §1. Hence the known rank-two theorem supplies the conductor-two comparison for the very entry selected here. This argument does not use a correspondence in higher ranks. It also gives a fallback in equal characteristic for this one comparison.

## 5. Conclusion and limits

Take rank one by reciprocity. The data above give a bijection respecting rank, Swan and full determinant or center. In all required pairs the ranks differ, so both Euler factors are one. The exponent and the central value determine the full gamma function. Apply the additive character change law using the matched determinants to return to conductor ideal $O$. The unramified shift law then lets us change the normalization uniformizer as well. Explicitly the matching extends equivariantly on unramified twists since the standard root in a wild row changes by the twisting scalar, and the tame rule is equivariant. Taking the normalized slice for any chosen uniformizer gives $C_F(N,1)$ for every $N$.

These tables compare all recorded pairs with $2r\le n$ in their range. They give neither the equal-rank identities nor an argument that a higher-Swan test in rank $r>1$ can be discarded. In particular the result for every $N$ at this **one** Swan bound cannot be substituted for the quantifier over all $W$ in [Swan bound](Swan-bound.md) or in [the prime-power criterion](Prime-power-test.md). I use published local-factor machinery and cited preprints as inputs. The proof here has not been peer reviewed.
