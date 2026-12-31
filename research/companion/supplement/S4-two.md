# Swan four in rank eight with two unramified self-twists

Local calculation for review · 30 December 2026

I take $F$ with residue field $\mathbf F_2$ in either characteristic, $t$ a uniformizer and $\psi$ of conductor ideal $\mathfrak p_F$. I use trace pullbacks and write $W$ for the central epsilon value. All counts are modulo unramified twist until I specify a lift. Write $E/F$ for the unramified quadratic extension, $k_E=\mathbf F_4$, and $c$ for a primitive cube root in $k_E$. I use the following short labels for the smaller tests at level $1/2$.

* $D$ is the rank-two Swan-one entry with trivial center and root one.
* $B_*$ is the rank-four Swan-two entry with two self-twists induced from upstairs label $1$. The three $B_i$ have the same rank, Swan and torsion with labels $\{c,c^2\}$ as in [R4-equal](R4-equal.md).
* $P$ is the rank-four Swan-two entry with one self-twist, taken in the orthogonal normalization of [R4-arithmetic §2](R4-arithmetic.md) before centering. Thus $\det P=\eta$, the unramified quadratic character. On the matrix side I take its partner from [Four-revisited](Four-revisited.md), using the same unramified shift.

In the table I give the **pair Swan** with each test. Add $8r$ for the ordinary conductor against rank $r$. All Euler factors are trivial. The same columns hold on the arithmetic and matrix sides.

| Type | Inertial classes | $D$ | $B_*$ | each $B_i$ | $P$ | Test separating centered lifts |
|---|---:|---:|---:|---:|---:|---|
| I | 1 | 6 | 12 | 16 | 10 | $D$ |
| II | 3 | 6 | 12 | 16 | 12 | $D$ |
| III | 9 | 8 | 16 | 14 | 16 | any $B_i$ |

These are all equal-level tests in ranks at most four. At different levels the pair Swan is $8r$ times the larger level, by the pure-break rule and [Bushnell–Henniart (5.4.1)](https://arxiv.org/pdf/1510.01528v2#page=24). All centers are tame, hence unramified here. There are four distinct lifts per row with center fixed on $t$. In the indicated column the Swan divided by two is odd, so a shift with $z^2\in\mu_4$ acts by a faithful power of $z^2$ on that factor. This gives simultaneous conductor matching for all 52 lifts. A separating test alone does not guarantee the same four possible values on both sides.

## 1. Arithmetic rows

By the unramified orbit description I take $\operatorname{Ind}_{E/F} A$ with $A$ of rank four, Swan two and torsion one, in a Frobenius orbit of size two on inertial classes. Indeed the restriction to inertia has two distinct constituents of dimension four and their stabilizer is $W_E$. Conversely each such pair of classes gives an irreducible induction with exactly two self-twists. By [R4-arithmetic §5](R4-arithmetic.md), $A$ is given by an unordered pair $\{a,b\}$ of distinct nonzero elements of $\mathbf F_{16}$ stable under fourth power, together with a tame character on $k_E^\times$. Write $d=a+b$. For each $d\in k_E^\times$ there is one split pair in $k_E$ and two nonsplit pairs.

For $d=1$ the split pair $\{c,c^2\}$ gives $P|_{W_E}$ up to tame twist. Only the two nontrivial residue twists contribute, forming type I. The two nonsplit pairs are exchanged by squaring, since a two-element set stable under squaring is fixed pointwise by fourth power. With their twists they give type II. Squaring exchanges $d=c$ and $d=c^2$, giving type III. The label transport to mixed characteristic is as in [R4-arithmetic §5.3](R4-arithmetic.md).

For every test $L$ the projection formula gives
$$
 \operatorname{Sw}_F((\operatorname{Ind} A)\otimes L)
 = 2\operatorname{Sw}_E(A\otimes L|_{W_E}).
$$
Over $E$ a rank-two Swan-one factor of label $h$ contributes three if $h=d$ and four otherwise by [Second-layer §1](Second-layer.md). The test $D$ gives $h=1$, the restriction of $B_*$ gives it twice, and that of each $B_i$ gives $c$ and $c^2$ once each. This proves the first three columns.

For $P$ and type III there is no cancellation on the last upper group, giving Swan sixteen downstairs. For type I, up to tame twist the tensor upstairs is $\operatorname{End}(P|_{W_E})$. It has one invariant line on wild inertia and fifteen dimensions of break $1/3$. Indeed the two independent projective translation groups of [R4-arithmetic §2](R4-arithmetic.md) persist through $1/3$ and disappear above it. Their lifts span the full matrix algebra. This gives Swan ten downstairs.

### The remaining equal-sum case

More generally two **distinct** unordered pairs of the same sum have tensor of pure break $3/8$ in this calculation. I give the next coefficient after the last scalar cancellation. Work first in equal characteristic over sufficiently enlarged unramified constants and use the simultaneous coordinates of [R4-arithmetic §5.1](R4-arithmetic.md)
$$
 M=4^6,\qquad v^3=t,\qquad Y^M+Y=1/v,\qquad
 y_x=\sum_{j=0}^{5}(\rho_xY)^{4^j},\qquad \rho_x^3=x,\quad \rho_x\in\mathbf F_M.
$$
Over this field the remaining sign for $D_x$ is the Artin–Schreier class of $y_x^3$. For two pairs $\{a,b\},\{a',b'\}$ the tensor is scalar there with class the sum of the four cubics. Tame twists are immaterial. Reduction of the $(i,j)$ term of $y_x y_x^2$ to odd pole degree gives
$$
 h=1+2^{|2i-2j-1|},\qquad \text{coefficient }\rho_x^h.
$$
The unique top coefficient $\sqrt{x}$ at $1+M/2$ sums to zero. The next degree is $1+M/8$ from exactly $(5,0),(0,4),(1,5)$. Their combined coefficient is $\rho_x^{1+M/8}$, whose eighth power is $x^3$. The eighth power of the sum for the two pairs is
$$
 a^3+b^3+(a')^3+(b')^3=d(ab+a'b')\ne0,
$$
since sum and product determine the pair. For $u>1/3$ the upper groups lie in the subgroup of the field of $Y$ and the index becomes $1+M(3u-1)$. Consequently the last nontrivial scalar is at $u=3/8$ and the entire tensor has this break. The length-one comparison of [Dyadic §4](Dyadic.md) preserves this calculation. Against $P$ in type II the answer is therefore $2\cdot16\cdot3/8=12$.

## 2. Matrix rows

I use the type and counting inputs of [Geometry-route §1](Geometry-route.md), the [unramified lifting and descent of endo-classes of Bushnell–Henniart, §2.3](https://arxiv.org/pdf/1103.5316v2#page=17) and [Orientation §§2–3](Orientation.md). The endo-class has ramification index four since $8/2=4$. Its residue degree $f$ is one or two. Lifting to $E$ gives an orbit of $f$ totally ramified degree-four classes at level $1/2$. Conversely the size of this orbit determines $f$ on descent. By [Second-layer §§2–3](Second-layer.md) over $E$ there are three such classes per leading label $d=\overline{t\beta^2}\in k_E^\times$ after removing the three choices of residue twist. The unique fixed class is the lift of the unique binary class of degree and ramification index four at this level, that of $P$. Its leading label is $1$. There are two further classes of label $1$, exchanged, and three pairs over $\{c,c^2\}$.

For the fixed class the multiplicity is two, and the regular characters of $\mathbf F_4^\times$ modulo squaring give one possibility. This is type I. For $f=2$ the multiplicity is one and there are three characters per descended class, giving the other two counts in the table. The division of the last twelve classes into types II and III can equally be made by the leading residue over $F$.

Here are details of that identification. In a degree-eight realization the stratum has period four and index two, hence is nonminimal with critical integer one. Its first approximation has the same level with no further positive jump strictly between $1/4$ and $1/2$, since its period divides four. It is minimal, hence has ramification index two. In the chain radical $\mathfrak P$ the parameters satisfy $\beta-\gamma\in\mathfrak P^{-1}$, so $t(\beta^2-\gamma^2)\in\mathfrak P$. The residue of $t\gamma^2$ generates the residue field of the approximation by minimality. In the full field the leading term of $t\beta^2$ is multiplication by its residue on each graded line. Passing to the interior lift over its unramified subfield $E$ reads this same residue with one of the two embeddings. Thus in type II the approximation has degree two and class that of $D$, and in type III it has degree four and the common class of the $B_i$. The latter is the unique degree-four class at level $1/2$ of ramification index two over the binary field. These classes and the class of $P$ are self-dual by uniqueness.

Write $\Phi_D,\Phi_B,\Phi_P$ for the structure functions of these three classes. $B_*$ has the class of $D$. On $[0,1/2]$ minimality gives
$$
 \Phi_D(x)=1/4+x/2,\qquad \Phi_B(x)=3/8+x/4.
$$
Their distance is $1/2$ since the slopes differ until then. The class of $P$ has distance $1/4$ to that of $D$ and slope $1/4$ below that distance, hence $\Phi_P(0)=5/16$. The full degree-eight classes have distance $1/4$ to their stated approximations. In type II the distance to $P$ is at most $1/4$ by ultrametricity and at least $1/4$ by the two different slopes $1/8$ and $1/4$ below that point. In type III the distance to $P$ is $1/2$. Applying the structure function of the test at the distance and multiplying by $8r$ proves all entries, including $32\Phi_P(0)=10$ for type I.

## 3. All phases on the repeated orbit I

Here I obtain a full half-rank comparison for **type I**, relative to the local inputs of [Binary-three §1](Binary-three.md) and the split matrix calculations in [Ueda's reduction R](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf). No assumption about matching two arbitrary quartics is needed.

Let $T'=\operatorname{Ind}_{E/F}\theta$ where $\theta$ is a nontrivial cubic residue character with $\theta(t)=1$. Thus $\det T'=\eta$. Take
$$
 X=P\otimes T'.
$$
It is the induction in type I with determinant one. For its matrix partner take the multiplicity-two type of the class of $P$. Use the field operator of its one-copy **matrix** partner for $T_1$ in [R §16.1](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=88). On the repeated space take the cuspidal sign of $\mathrm{GL}_2(\mathbf F_2)$ and simultaneous multiplier $r_+=\eta\circ N_{H/F}$ for the totally ramified parameter field $H$ of $P$. This is the prescription of R (21.1)–(21.2) with the one-copy scalar absorbed into $T_1$. The restriction of $r_+$ to ground scalars is trivial and the squared one-copy center is one, as required.

For a test $L$ of rank at most four outside the inertial class of $P$ I have on each side separately
$$
 W(X\times L)=W(P\times L)W(P\eta\times L)
             =(-1)^s W(P\times L)^2,\qquad
 s=\operatorname{Sw}(P\times L).                                      \tag{1}
$$
On the arithmetic side $P\otimes L$ has no wild invariants since $P$ is irreducible on wild inertia and a tame twist of $P$ in this rank over $F$ is just an unramified twist. Apply [Deligne–Henniart 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) with $T'-1-\eta$. On the matrix side use [R, Propositions 18.18–18.19](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=125) as in [Quartic-pairs §1](Quartic-pairs.md). The simultaneous multiplier equals the product for the two one-copy choices $P,P\eta$ on the same parameter, including on a prime. Their class is disjoint from that of the test since the smaller ranks cannot realize it and in rank four the single residue character gives just one inertial class. The replacements here are local identities on the two sides. I still have to compare the squares.

For the stated representatives the resulting roots are as follows. Shift a test by $\nu_v$ and $X$ by $\nu_z$ by multiplying the displayed root by $(vz)^{\operatorname{Sw}(X\times L)}$. Shifting $X$ by $z\in\mu_8$ modulo sign gives its four distinct centered lifts.

| Test representative $L$ | $W(X\times L)$ |
|---|---|
| Tame with determinant one | $1$ |
| Rank three or four of Swan one, self-dual lift | $1$ |
| $D$ | $-1$ |
| Centered $B_*$ | $1$ |
| Centered $B_i$ with label $(c,\xi)$ | $\xi(c)$ |
| $P$ | $1$ |
| Any level $y>1/2$ | $W(L)^8$ |

Indeed all rank-one and rank-two comparisons in (1) already follow from [Four-revisited](Four-revisited.md) and the supplied quartic map. Against any tame test the standard value $W(P)=-1$ and the twist rule give the first row, using the scalar-class replacement on the matrix side. For the other self-dual tests outside $P$ use duality to square their pair factors with $P$. All centers and determinants here are trivial on $-1$. The Swan $s$ is odd for $D$ and even for the other indicated self-dual rows. The Swan-one rows in ranks three and four admit these lifts by [Dyadic](Dyadic.md), as does $B_*$ by [Standard §2](Standard.md) since the regular cubic characters are conjugate and $b=\pm1$.

### 3.1. The three other torsion-two tests

Start at $\xi=1$ in the $B_i$ family, a self-dual entry. Compare with $(c,\xi)$ using [R, Proposition 7.5](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=42) with the varying entry first and $P$ self-dual second. Write $\beta$ for the varying type's parameter with $\overline{t\beta^2}=c$. The degree-four polynomial $p_P$ of the fixed type has leading graded expression $(Z^2+t^{-1})^2$ by [Four-revisited §2](Four-revisited.md). Hence
$$
 \overline{t^2p_P(\beta)}=(c+1)^2=c.
$$
The type change is a tame character restricting to $\xi$ on residue units and to one on ground scalars. The factor ratio is therefore $\xi(c)^{-1}$.

On the arithmetic side the changing inducing entry over $E$ is $D_c\tau\nu$ where $\tau^2=\xi$ on units, $\tau(t)=1$, and $\nu$ is unramified with $\nu(t)^2=1$ as in [R4-equal §1](R4-equal.md). Up to unramified signs the tensor upstairs before the change is
$$
 D_{c^2}\otimes\operatorname{End}D_c.
$$
The second factor has determinant one and breaks at most $1/3$. Its insertion preserves the tame twisting element of four copies of $D_{c^2}$. Indeed the ratio comparing the insertion with four copies has order a power of two by [Deligne–Henniart 4.2](https://publications.ias.edu/sites/default/files/Number43.pdf#page=20), before and after a cubic twist. Its change under that twist has order dividing three by 4.6. The unramified sign disappears by Swan four. Thus the ratio is $\tau(c^2)^{-4}=\xi(c)^{-1}$ here too. Squaring in (1) gives the entry shown.

### 3.2. The shared class

In $P\otimes P=\mathbf1\oplus S$ the wild remainder has Swan five by §1. The root $W(S)$ squares to one by self-duality. Thus $W(S\otimes T')=-1$ by the tame replacement and $\det T'=\eta$. Also $W(T')=-1$ by the unramified quadratic induction constant and the cubic residue Gauss sum upstairs. This gives $W(X\otimes P)=1$.

Apply [R, Theorem 16.2](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=88) with the second type the dual of the one-copy type, so $r_-=1$. The sign on $-1$ and the quadratic residue character are trivial. The comparison over $H$ is the depth-zero cuspidal of rank two with center the unramified quadratic, against the trivial line. Its standard value for conductor ideal $\mathfrak p_H$ is $-1$ by the same tame rank-two calculation (or the local rank-two theorem). Its exponent there is zero. For the actual additive character in Theorem 16.2 the exponent is ten, by the equality of gamma functions, the conductor table and $q_H=2$. Thus the additive scaling has valuation five and the center changes $-1$ to $1$. This proves the common-class row.

## 4. Deeper tests on type I

It remains to justify the last row of §3 for all tests of ranks three and four. Here $s=4\operatorname{Sw}(L)$ is even, and I prove
$$
 \left(W(P\times L)/W(L)^4\right)^2=1.                            \tag{2}
$$

### 4.1. Matrix calculation

Use [Separated §§2–4](Separated.md) with the first space of rank four and level $b=1/2$. Compare $P$ with the depth-zero row of trivial center. In the forward translation keep the central factor $\eta(d_0^{-1})$, which squares to one. For $P$ the coefficient bounds are $v(a_j)\ge -m_j$ with
$$
 (m_1,m_2,m_3,m_4)=(0,0,1,2)
$$
by the leading relation in §3.1. Since $r\le4$, the allowed $y>1/2$ satisfy $y\ge2/3$. For every such $y$,
$$
 (j-1/2)y>m_j,\qquad (j-1)y\ge m_j\quad(2\le j\le4),\qquad
 \lceil iy\rceil-i/2\ge1/2\quad(1\le i\le4).
$$
The first inequality holds also at $j=1$. These give identical weak values and graph character, then at most a residue sign after the subleading frame cancellation in the reverse translation. The forward translation increment has shift at least $1/2>b/2$, so the strict character reads it and the trace is integral. This also costs at most a residue sign. The reference root is $W(L)^4$ by scalar-class replacement. This proves (2) including the two depths $2/3,3/4$ strictly below one.

### 4.2. Arithmetic at and above one

Strict [Deligne–Henniart 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) suffices above one since $\det P$ is quadratic. At one decompose $L$ virtually in a finite quotient as a sum of inductions of lines $\chi$ from fields $M/F$ whose Weil groups contain $G_F^1$, with the lines nontrivial on it, by [Deligne–Henniart, Proposition 2.2](https://publications.ias.edu/sites/default/files/Number43.pdf#page=13). Unramified translation permits finite image. Induction constants cancel in the ratio. For wild $M/F$ the index change has a positive jump below one and is strictly below its endpoint chord at $1/2$ as in [Eight-arithmetic §4](Eight-arithmetic.md). Strict comparison over $M$ again gives a sign. For tame $M/F$ put $b=e(M/F)$, odd. The line has break $b$ and $P_M$ has break $b/2$.

Here is the needed sign variant of [S3-endpoint §1](S3-endpoint.md), with additive character of conductor ideal $\mathfrak p_M$. Choose $C$ of valuation $-b$ linearizing $\chi$ on $1+\mathfrak p_M^{(b+1)/2}$. Apply the same Brauer decomposition to $P_M$, with inducing lines $\xi$ over $N/M$ and subgroup containing $G_M^{b/2}$. Write $e=e(N/M)$, $D$ for the excess different and $h=eb/2$. Then $\xi$ has positive integral break $a=h-D$, so $e$ is even, $D\ge1$, $h>a$. The pullback $\chi_N$ has break $2h-D$ and the trace additive character has conductor ideal $\mathfrak p_N^{1-D}$. For $v_N(z)\ge h$ one has
$$
 \chi_N(1+z)=\psi_N(Cz)\psi_M(C e_2(z)),
$$
where $e_2$ is the second elementary symmetric sum of conjugates. Indeed the trace has valuation at least $(b+1)/2$ by the trace ideal formula with $D\ge1$, the second term at least $b$ and all higher terms greater than $b$. The last factor is a residue sign, trivial for $v_N(z)>h$.

In both Tate sums with additive argument $Cu$, averaging over $1+\mathfrak p_N^{h+1}$ retains only $u=1+v$ with $v_N(v)\ge a$. Choose $\delta$ of valuation $-h$ reading $\xi(1+v)=\psi_N(\delta v)$ on this digit and multiply $u$ by $1+\delta/C$. The summand changes by
$$
 \psi_N(\delta v)\,\psi_M(C e_2(\delta/C))^{-1}.
$$
This is constant on each such orbit since $v_N(\delta^2/C)=0\ge1-D$ and $h>a$. Therefore only a single value of $\xi(u)$ survives and that value is a sign. The ratio of the two roots upstairs is $\xi(C^{-1})$ times a sign. The permutation representation $\operatorname{Ind}_{N/M}1$ has last break below $b/2$, so strict comparison for it supplies its determinant at $C^{-1}$. By induction and the induced determinant formula the combined evaluation over all lines is $\det P_M(C^{-1})$ times a sign. This is real, which proves (2) also at one. This reasoning uses only the residue sign in the quadratic term and works in mixed characteristic.

### 4.3. Arithmetic at $2/3$

For both remaining depths work over $\mathbf F_2((t))$ and transfer by [Dyadic §4](Dyadic.md). All breaks used in the final ground identities are below one. Write $K_0=F(w)$ with $w^3=t$. Use [S3-endpoint §2](S3-endpoint.md) to express $P|_{W_{K_0}}=\operatorname{Ind}_{K/K_0}\rho$ with $K/K_0$ totally ramified of degree four and line $\rho$ of break three. The permutation action on the four lines has unique positive break one and inertia acts by the four translations. Thus above one the index change is $x\mapsto1+4(x-1)$ and the different exponent is six.

Here $\rho$ is quadratic. Indeed every nonzero translation in either quaternion factor lifts to operators squaring to $-1$ on that factor. Each nonzero element of the isotropic graph in S3-endpoint has both components nonzero. Its lifts on the tensor square to $+1$, and central lifts are signs. Consequently the four distinct weight lines for this subgroup are defined over the reals in the orthogonal model. Their stabilizers act by real finite-order scalars.

By [S3-fields §4](S3-fields.md) write the rank-three test as $\operatorname{Ind}_{K_0/F}\chi$, with $\chi$ of break two, $\chi(w)=-1$, $\chi(1+w)=\pm\mathrm i$. It has $W(L)^8=1$. The two inductions identifying $W(P\otimes L)$ with $W_K(\rho\chi_K)$ have constants squaring to one, by duality of the permutation representations in characteristic two. I show that this last root is real.

The line $\chi_K$ has break five and $\psi_K$ has conductor ideal $\mathfrak p_K^{-2}$. Use $C=w^{-2}$ of valuation $-8$ in the Tate sum. For $z\in\mathfrak p_K^4$,
$$
 \chi_K(1+z)=\psi_K(Cz).
$$
Indeed the trace has valuation at least two over $K_0$ and $e_2(z)$ has valuation at least three. In the borderline case $v_K(z)=4$ the four conjugates have common leading term $w$, and $\binom42$ is even. Higher elementary sums also vanish on this digit. The line $\rho$ is trivial on this averaging subgroup. Consequently averaging the Tate sum over $1+\mathfrak p_K^4$ forces the unit variable into $1+\mathfrak p_K^2$.

The norm of this latter group lies in $1+\mathfrak p_{K_0}^2$. The trace bound is again two by the different. For $v_K(z)=2$ the four leading terms still coincide since their squares agree with the leading term of $w$. Hence $e_2(z)$ has valuation at least two, and the higher sums do as well. Thus $\chi_K$ is real on the surviving units. The exterior character value at $C$ is real by $\chi(w)=-1$ and quadraticity of $\rho$. Every additive value is a sign. This proves (2).

### 4.4. Arithmetic at $3/4$

Now $L$ has rank four and Swan three. It is irreducible on wild inertia by the coprime argument of [S3-endpoint §2](S3-endpoint.md). Its last upper character is scalar. Put $V=L|_{W_K}$. The two index changes give $3/4\mapsto9/4\mapsto6$. In particular $V$ has a single nontrivial scalar character at six. This character agrees there with a ground line $\alpha$ of break six over $K$. Indeed in a common finite quotient there is at most one nontrivial invariant character of the last group over a binary residue field by [Second-layer §1](Second-layer.md).

I claim
$$
 \left(W_K(V\rho)/W_K(V)\right)^2=1.                                \tag{3}
$$
Take a Brauer decomposition of $V$ as above, projecting to its scalar character on the last group. For each inducing line $\lambda$ over $M/K$ the subgroup contains $G_K^6$ and the restriction of $\lambda$ there equals that of $\alpha$. For wild $M/K$ strict convexity relative to the endpoint chord gives a strict comparison of the breaks of the pullback $\rho_M$ and $\lambda$ at the halfway point. The ratio is a sign by quadraticity and its square is $1=(-1)^{[M:K]}$.

For tame $M/K$ of ramification index $e$ and residue degree $f$, put $h=3e$. Then $\lambda$ has break $2h$ and $\rho_M$ break $h$. In a uniformizer $\pi$ of $M$ write $\ell,\delta$ for their leading coefficients on $1+\pi^{2h}x$ and $1+\pi^h x$ respectively, using the absolute trace sign $\Psi$. One has $\ell=\delta^2$. Indeed $\lambda$ agrees with $\alpha_M$ on the top digit and both original coefficients over $K$ are one. If $\bar u$ is the residue of $\pi^e/\pi_K$, the norm on these two digits gives $\ell=\bar u^6$ and $\delta=\bar u^3$ since $e$ is odd.

In the two Tate sums, averaging over $1+\mathfrak p_M^{h+1}$ retains the same single unit coset modulo $1+\mathfrak p_M^h$, since the characters agree on the averaging group. More explicitly, the linearizing coefficient of $\lambda$ there determines the additive argument times the surviving unit modulo the annihilator of $\mathfrak p_M^{h+1}$. In that coset write units as $u_0(1+\pi^h x)$. The summands now factor through the residue $x$. After division by the value at zero the first summand $g$ satisfies
$$
 g(x+y)=g(x)g(y)\Psi(\ell xy)
$$
by the cross term in the multiplication of the two units. The second summand is $g(x)\Psi(\delta x)$. Translating the sum by $\delta/\ell$ shows the ratio is $g(\delta/\ell)^{-1}$ up to a sign from the quadratic character on the exterior factors. Squaring gives $\Psi(\delta^2/\ell)=(-1)^f=(-1)^{[M:K]}$. Induction constants cancel, and the sum of the degrees with Brauer coefficients is four. This proves (3).

Write $\Theta=\operatorname{Ind}_{K/K_0}1$ and $L_0=L|_{W_{K_0}}$. By induction in equal dimensions (3) proves that $W_{K_0}(P|_{W_{K_0}}\otimes L_0)/W_{K_0}(\Theta\otimes L_0)$ squares to one. The largest break of $\Theta$ is $1<9/8$, so strict comparison replaces the denominator by $W_{K_0}(L_0)^4$ up to a sign. Put $R=W_F(P\otimes L)/W_F(L)^4$. The cubic tame permutation comparison and its quadratic determinant now give $R^6=1$. Indeed induction constants cancel and the tame comparisons give third powers times signs. Also $R$ has order a power of two by [Deligne–Henniart 4.2](https://publications.ias.edu/sites/default/files/Number43.pdf#page=20) applied to $P-3\mathbf1-\eta$ against $L$, since $1/2<3/4$ and the remaining unramified correction is a sign. Thus $R^2=1$. This finishes the table.

### 4.5. Tests of level at least one on all thirteen classes

In fact for **every** centered row $Z$ of types I, II and III I obtain $W(Z\times L)=W(L)^8$ at $y\ge1$, independently of the choice of centered lift.

For the matrix calculation apply [Separated §§2–4](Separated.md) directly in rank eight with $b=1/2$. At $y=1$ the weak inequality $(j-1/2)y>\lfloor j/2\rfloor$ holds, and the reverse condition $(j-1)y>\lfloor j/2\rfloor$ for $j\ge2$ has only the equality at $j=2$. The leading relation after setting graded $t$ to one is $(Z_0^2+d)^2(Z_0^2+d^2)^2$ in a polynomial variable $Z_0$. Indeed the chain map of the square times $t$ acts on the two-dimensional residue grades by the two conjugate eigenvalues, counting multiplicity, as in §2. Thus $\overline{ta_2}=0$ and even the reverse exception disappears. In the forward calculation the only possible equality $\lceil iy\rceil-i/2=1/2$ is at $i=1$. The trace of the square of the companion, $a_1^2-2a_2$, is integral, killing this term as in [Four-revisited §2](Four-revisited.md). The inequalities are strict for $y>1$.

For the arithmetic calculation the strict case follows from Deligne–Henniart. At one use the first decomposition of §4.2 with $Z$ in place of $P$. The wild extensions again give strict comparison, now with determinant one. For tame $M/F$ the restriction of $Z$ is a sum of two rank-four entries if $E\subset M$, or one induction of a rank-four entry from the unramified quadratic extension of $M$ otherwise. This follows by the double-coset formula. Each rank-four entry has break $b/2$ with a single scalar character at that break by §1 and tame restriction.

I record why the sign in the second decomposition of §4.2 is exactly one for each such entry $U$. Work over the field of the entry, retaining the notation $M$ there, with the trace additive character and pulled-back $\chi$ if the unramified quadratic step was needed. The linearizing element $C$ remains valid after this step since quadratic terms in the norm at $(b+1)/2$ have valuation greater than $b$. Choose the Brauer lines $\xi$ for $U$ with the same last scalar restriction. As in [S3-endpoint §1](S3-endpoint.md), their $\delta$ have the same leading term, including all conjugates. To see this take a common normal compositum of the inducing fields. Its last break is strictly below $b/2$, since the upper group at $b/2$ lies in every conjugate of each inducing subgroup. On its unit grade corresponding to $b/2$ the pulled-back lines agree by reciprocity. The norm is the trace on that grade modulo the next target digit by [Deligne–Henniart, Proposition 3.8 and Corollary 3.12](https://publications.ias.edu/sites/default/files/Number43.pdf#page=19). Trace transitivity identifies the leading terms by the perfect residue pairing. Thus $\kappa=\overline{\delta^2/C}$ lies in the base residue field and is common to the lines. Each remaining sign is
$$
 \psi_M(C e_2(\delta/C))=\Psi(\kappa)^{[N:M]/2},
$$
where $\Psi$ is the residue character, since $\binom{[N:M]}2\equiv[N:M]/2\bmod2$. Their combined exponent is $\dim U/2=2$. The comparison therefore gives precisely $\det U(C^{-1})$. For induction from the unramified extension, induction constants cancel against induction of four trivial lines twisted by the same pulled-back $\chi$. The latter comparison gives the determinant of four copies of the permutation representation at $C^{-1}$ by strict comparison. The induced determinant formula, or multiplication in the split case, now gives $\det(Z|_{W_M})(C^{-1})=1$. This proves the assertion.

## 5. Scope

The phase result uses the proposed split integral comparisons of the preceding notes and the indicated local theorems. It gives one orbit with every rank-one through rank-four test at arbitrary depth, including the shared class. The table extends by unramified shifts and the usual additive-character change, since the conductors and centers agree. Arbitrary character twists can be moved to the lower test with the twist-compatible lower maps. For types II and III this calculation alone leaves the alignment inside each fiber and the phase comparisons below level one open. [S4-interior](S4-interior.md) and [S4-contact](S4-contact.md) give the subsequent proposed resolution.
