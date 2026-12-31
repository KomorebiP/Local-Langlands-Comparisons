# Four binary Weil orbits at rank eight and Swan three

Arithmetic construction and cubic tests · 30 December 2026

Let $F$ have residue field $\mathbf F_2$. I first use $F=\mathbf F_2((t))$ and the additive character $\psi$ reading the constant coefficient as a sign. On each extension use its trace pullback. Write $W$ for the central epsilon value at $1/2$, $\nu_z(t)=z$ for an unramified twist, $\eta=\nu_{-1}$ and $\operatorname{AS}(f)$ for the quadratic character defined by $X^2+X=f$. Use [Wild-route §5](Wild-route.md) for the symplectic Swan-one representations $D_h$ of rank $h$ a power of two in a specified variable. I use only their explicit arithmetic construction.

## 1. The entries

For $j=4,8$ put $L_j=F(u)$ with $u^j=t(1+u)$. In the second row take $D_2$ in variable $u$ over $L_4$. Let $E=F(w)$, $w^3=t$. Let $C$ be the normalized rank-three Swan-one test with trivial determinant and $W(C)=1$. The four representatives before determinant normalization are as follows. For $H,Q$ choose the sign of the self-dual lift with standard root one. Write $\epsilon=+1$ or $-1$, and $\mathrm i=\sqrt{-1}$.

| Name | Construction | Determinant at $t$ | $W(V)$ | $W(V\otimes C)/W(V)^3$ |
|---|---|---:|---|---:|
| $H$ | Pull back $D_8$ along $T=t^3$ | $1$ | $1$ | $-1$ |
| $Q$ | $\operatorname{Ind}_{L_4/F} D_2$ | $1$ | $1$ | $1$ |
| $M_\epsilon$ | $\operatorname{Ind}_{L_8/F}\lambda_\epsilon$ | $-\epsilon\mathrm i$ | $-(1+\epsilon\mathrm i)/\sqrt{2}$ | $\epsilon\mathrm i$ |

Here $\lambda_\epsilon$ has conductor three, $\lambda_\epsilon(u)=1$ and $\lambda_\epsilon(1+u)=\epsilon\mathrm i$. The units modulo $1+u^3 O_{L_8}$ are cyclic of order four. The two monomial entries are contragredient to each other. Both $H,Q$ are symplectic, the latter by orthogonal direct sum of the alternating forms on the cosets. The square of their root is one by self-duality, and the twist by $\eta$ changes its sign since the Swan exponent is three. This justifies the sign convention once the Swan calculation below is in hand.

The ratio in the last column is invariant under twisting $V$ by any unramified character. For each row normalize the determinant by choosing $z^8=\det V(t)^{-1}$ and taking $V\nu_z$. Then the standard value is $W(V)z^3$. The eighth powers of the normalized standard roots are $1,1,-\mathrm i,\mathrm i$ in order $H,Q,M_+,M_-$. In each row its eight normalized lifts have distinct standard roots. On all four normalized rows the root against **any** rank-three Swan-two test $B$ is $W(B)^8$. The exponent for this comparison is $16$, while for $C$ it is $9$.

## 2. The break, irreducibility and count

Tame cubic restriction multiplies the sole break of $D_8$ by three, giving $3/8$ on $H$. For $L_j$ the different exponent is $j$ by differentiation. Over constants containing $\mathbf F_j$, with $v^{j-1}=t$ and $x=u/v$, the splitting field is given by
$$
 x^j+x=1/v .
$$
This has degree $j$ over the field of $v$ by valuations. Translations $x\mapsto x+a$ for $a\in\mathbf F_j$ change $1/x$ in valuation two for $a\ne0$. The only positive break of the permutation action is therefore $1/(j-1)$ over $F$. Beyond this break, the upper index change from $F$ to $L_j$ is $b\mapsto jb-1$. Indeed the corresponding function to the splitting field is $(j-1)b$ up to the break, then $1+j((j-1)b-1)$. Over $L_j$ the splitting field is tame of ramification index $j-1$. Divide the displayed index by this ramification index.

For $Q$ the inducing break $1/2=4(3/8)-1$ and for $M_\epsilon$ the inducing break $2=8(3/8)-1$ thus give the sole break $3/8$ in each induction. Explicitly the upper group at $3/8$ fixes all cosets, acts without invariants on every conjugate block, and the groups above act trivially. Every constituent has this break, so integrality of Swan forces its dimension divisible by eight. This proves irreducibility. The inertia restriction is irreducible as well, since the number of conjugate constituents divides both eight and three by [Geometry-route §1.3](Geometry-route.md). Restriction to wild inertia stays irreducible by cyclic tame inertia of odd order. In particular the unramified self-twist count is one.

The permutation determinant for $L_8/F$ is trivial because the root permutations are affine on the three-dimensional binary vector space $\mathbf F_8$. Translations and elementary transvections are even, as in [Eight-arithmetic §1](Eight-arithmetic.md). The induction determinant on $M_\epsilon$ is therefore $\lambda_\epsilon|_{F^\times}$ by transfer. It is trivial on units and takes $t=u^8/(1+u)$ to $-\epsilon\mathrm i$. The symplectic rows have determinant one. Distinctness up to unramified twist follows from the cubic ratios proved below. The number of such classes is exactly four by [Henniart, Théorème 1.3](https://www.numdam.org/article/ASENS_1988_4_21_4_497_0.pdf#page=3) in the form of [Geometry-route (1) and §1.3](Geometry-route.md), namely $2^{3-1}$ since $\gcd(8,3)=1$. Thus the constructions exhaust them.

## 3. Standard values and the first cubic comparison

For a line of conductor $a>0$ and additive conductor ideal $\mathfrak p^{-d}$, take a Tate argument $c$ of valuation $-a-d$. With this convention the root is
$$
 q^{-a/2}\chi(c)^{-1}
 \sum_{U\in O^\times/(1+\mathfrak p^a)}\chi(U)^{-1}\psi(cU).
$$
Induction constants for permutation representations in characteristic two equal the root of their determinant by [Deligne (1.4)–(1.5)](https://publications.ias.edu/sites/default/files/Number26.pdf#page=3), applied after subtracting the determinant and trivial copies. In particular $L_8/F$ has induction constant one. The trace additive character on $L_8$ has $d=0$ by the different, and $\operatorname{Tr}(u^{-k})=1$ for $1\le k\le7$, by the polynomial of $u^{-1}$ and Newton sums. With $c=u^{-3}$ the sum for $\lambda_\epsilon$ on $1+xu+yu^2$ is
$$
 2^{-3/2}\sum_{x,y=0,1}(\epsilon\mathrm i)^{-x}(-1)^y(-1)^{1+x+y}
 =-(1+\epsilon\mathrm i)/\sqrt2.
$$

Let $\chi=\operatorname{AS}(1/w)$. The permutation representation $\mathcal P_E$ of the tame cubic has determinant $\eta$ since Frobenius interchanges two nontrivial cube roots of unity. Its induction constant is $-1$. The trace additive character on $E$ again reads the constant term. The line $\chi$ is trivial at $w$ and on $F^\times$, with $W_E(\chi)=1$ by Tate's sum. Consequently $C=(\operatorname{Ind}_{E/F}\chi)\eta$ has determinant and root one, and is the asserted rank-three row by [Dyadic §2](Dyadic.md).

For any row $V$ here put $V_E=V|_{W_E}$. By induction and [Deligne–Henniart 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) with tame virtual representation $\mathcal P_E-3\mathbf1$,
$$
 W_E(V_E)=W_F(V\otimes\mathcal P_E)=-W_F(V)^3 .
$$
Indeed the twisting element has valuation three, giving $\eta(t)^3=-1$. Since $3/8>1/3$ the tensor exponent is nine, so the additional twist $\eta$ in $C$ gives
$$
 \frac{W_F(V\otimes C)}{W_F(V)^3}
 =\frac{W_E(V_E\chi)}{W_E(V_E)}. \tag{1}
$$

**The two symplectic rows.** For $Q$, the extension $L_4 E$ is a field since the degrees are coprime. There $x=u/w$ has $x^4+x=1/w$. Hence $\chi$ becomes trivial, using $x^2+x$ as an Artin–Schreier root. The projection formula shows $Q_E\chi\simeq Q_E$.

For $H$, use [Wild-route §5](Wild-route.md) with $v=w$, so $v^9=t^3$ and the equations above $E$ are
$$
 y^{64}+y=1/w,\qquad Z^2+Z=y^9 .
$$
In the translation group with center acting by the negative sign, choose a lift $T_1$ of translation by one. The commutator with a lift of translation by $a\in\mathbf F_{64}$ acts by $(-1)^{\operatorname{Tr}_{64/2}(a)}$. This is exactly $\chi$ on translations, using $\sum_{j=0}^5 y^{2^j}$ as root. Frobenius squaring constants and fixing $y,Z$ acts trivially on this root. On $T_1$ it changes the central digit by one since this digit solves $b^2+b=1$. Thus conjugating the representing matrices by the operator of $T_1$ twists them by $\chi\eta_E$, where $\eta_E$ is unramified quadratic over $E$. These checks suffice because the translations, central sign and this Frobenius generate the action up to scalars. Therefore $H_E\chi\simeq H_E\eta_E$, and (1) is $-1$ since the Swan over $E$ is nine.

**The monomial rows.** Put $K=EL_8$. This is $\mathbf F_2((s))$ with $s^3=u$ and $w=s^8(1+s^3)^{-1/3}$. Over $K$ the class of $1/w$ reduces to $s^{-5}$, since
$$
 w^{-1}=s^{-8}+s^{-5}+s^{-2}+O(s),
$$
and $s^{-8}$ and $s^{-2}$ have the same Artin–Schreier class. The restriction $\lambda_K$ of $\lambda_\epsilon$ has conductor seven by tame cubic restriction, while the trace character has $d=2$. By induction, (1) is $W_K(\lambda_K\chi_K)/W_K(\lambda_K)$, with $\chi_K=\operatorname{AS}(s^{-5})$.

The Tate argument is $s^{-9}$ for both sums. The exterior factors are one since the lines are trivial at $s$. On $1+s,1+s^3,1+s^5$ the values of $\lambda_K$ are $\epsilon\mathrm i,-\epsilon\mathrm i,1$ by the cubic norm. The values of $\chi_K$ are $-1,1,-1$ by the Artin–Schreier residue formula, for example [Kosters–Wan, Theorem 4.5](https://arxiv.org/pdf/1607.00523#page=17). For $P=(1+s)^a(1+s^3)^b(1+s^5)^c$ with $0\le a<8,0\le b<4,0\le c<2$, these are all the unit representatives, by the successive lowest binary powers. Writing $P_j$ for a coefficient, the trace sign is $(-1)^{1+P_3+P_6}$ by the cubic trace and the trace of $u^{-k}$. The unnormalized denominator and numerator are respectively
$$
 \sum_{a,b,c}(\epsilon\mathrm i)^{b-a}(-1)^{1+P_3+P_6}
   \big(1,(-1)^{a+c}\big)
 =8(-1+\epsilon\mathrm i,-1-\epsilon\mathrm i).
$$
For a short check use $P_3=\binom a3+b$ and $P_6=\binom a6+b\binom a3+\binom b2+ac$ modulo two. Summing first in $c$ leaves even $a$ in the denominator and odd $a$ in the numerator. This gives (1) equal to $\epsilon\mathrm i$.

## 4. The second cubic comparison

Represent a normalized inertial orbit of Swan two in rank three by $B=\operatorname{Ind}_{E/F}\beta$, with $\beta$ of conductor three, $\beta(w)=-1$ and $\beta(1+w)=\pm\mathrm i$. These two choices give classes irreducible on inertia. Indeed over unramified constants the cubic conjugates have distinct squares by the classes $\operatorname{AS}(\zeta/w)$ for the three cube roots $\zeta$ of unity. The two choices agree after no conjugation on inertia since they differ on $1+w$ and only the identity conjugation fixes the leading square class. Equivalently one may first compare on wild inertia, where the difference of the two choices is still nontrivial. This exhausts the two inertial orbits by the count in §2 with $n=3$. The induction determinant is one, and $W(B)^8=1$ from the four-term Tate sum over $E$ at $w^{-2}$ and the cubic induction constant. It suffices to treat these two choices. Under any unramified twist of $B$ both sides of the proposed identity change with exponent $16$.

I compute $W_F(V\otimes B)=W_E(V_E\beta)$ on the initial lifts. The induction constant disappears to power eight. In each calculation the comparison has sole break $2/3$ downstairs and exponent $16$.

### 4.1. The lift $Q$

Over $M=EL_4$ the character $\beta_M$ has break $1+4(2-1)=5$ by the splitting equation of §3. Its square is trivial since $\beta^2=\chi$ and $\chi_M=1$. Meanwhile $D_2|_{W_M}$ has break $3/2$ by tame cubic restriction from $L_4$. Strict Deligne–Henniart gives the pair root $W_M(\beta_M)^2=1$, since $D_2$ has determinant one. The induction constant for $M/E$ is squared, giving one by duality of the orthogonal permutation representation in characteristic two. Thus the answer is one.

### 4.2. A monomial form of $H_E$

In the tower of §3 the translation subgroup $\mathbf F_8\subset\mathbf F_{64}$ is maximal isotropic for the commutator form. Indeed the absolute trace of a product of its elements vanishes in the quadratic extension. Its abelian preimage has eight weight lines above the nontrivial central sign, since the whole translation group permutes these eight characters transitively by nondegeneracy. The representation has dimension eight. Compose a Frobenius lift with a translation by $l$ to preserve a chosen line. On $y^8+y$ this lift adds $l^8+l$. Choose an algebraic constant $d_0$ such that $d_0^2+d_0=l^8+l$. Then the lift fixes $x=y^8+y+d_0$ and $\delta=d_0^8+d_0\in\mathbf F_2$, as follows by squaring $\delta$.

Thus $M=E(x)$ with $x^8+x=w^{-1}+\delta$ is of degree eight by valuation and its Weil group stabilizes the chosen line. Indeed the inertia fixing $x$ is precisely the preimage of $\mathbf F_8$ and the indicated lift supplies Frobenius. Hence $H_E=\operatorname{Ind}_{M/E}\rho$ for a line $\rho$. The permutation determinant is one by the affine argument, so $\rho|_{E^\times}=1$ by transfer. The upper index change for $M/E$ above one is $b\mapsto1+8(b-1)$ by the translation equation. Consequently $\rho$ has break two from $9/8$ and $\beta_M$ has break nine from two. Put $\pi=1/x$. The trace character on $M$ has $d=6$ by different exponent fourteen, using the same translation equation. Use $c=w^{-2}$, of valuation $-16$, in Tate's sum for $\rho\beta_M$.

On $Z\in\pi^5O_M$ one has
$$
 \beta_M(1+Z)=\psi_M(w^{-2}Z).
$$
Indeed the first norm row of §4.4 gives the sign $-1$ on $1+\pi^9$ and $+1$ on the other generators $1+\pi^j$ for $5\le j\le8$. The traces of $\pi^j$ for $1\le j\le8$ are $p^j$ with $p=w/(1+\delta w)$, and the ninth is $p^9+p^2$ by the polynomial $\pi^8+p\pi^7+p=0$. These give the very same signs. Both characters vanish additively on increments of valuation at least ten, and multiplication of increments of valuation five or more gives that bound. This proves the formula. The extra line $\rho$ is trivial on the averaging subgroup. Averaging over $1+\pi^5O_M$ now forces the Tate units to be one modulo $\pi^5$. Their contributions are equal and positive, since $\psi_M(w^{-2})=1$ by even degree. The exterior factor is one by $\rho(w)=1$ and $\beta_M(w)=\beta(w)^8=1$. The induction constant is one by the permutation determinant. Hence the answer is one.

### 4.3. The two $M_\epsilon$

Let $\mathcal P_8=\operatorname{Ind}_{L_8/F}1$. Its determinant is trivial and its largest break $1/7$ is less than $1/3$. Thus $W_F(\mathcal P_8\otimes B)=W_F(B)^8$ by strict Deligne–Henniart. By the projection formula and dimension-zero induction, with the same $K=EL_8$ as in §3,
$$
 \frac{W_F(M_\epsilon\otimes B)}{W_F(B)^8}
  =\frac{W_K(\lambda_K\beta_K)}{W_K(\beta_K)} .
$$
The break of $\beta_K$ is $13$, since the upper index change of $K/E$ beyond $3/7$ is $b\mapsto 8b-3$ by tame cubic base change of the calculation in §2. One can see this by passing first from $E$ to $F$ by division of the index by three, then to $L_8$ by the change of §2 and finally up to $K$ by multiplication by three. The additive character has $d=2$. For $Z\in s^7O_K$ one has
$$
 \beta_K(1+Z)=\psi_K(cZ),\qquad c=s^{-16}(1+s^6).
$$
Indeed the norm calculation in §4.4 gives minus signs precisely at digits $j=10,13$ among $7\le j\le13$. For $s^{-16}s^j$ the additive signs are negative at $j=7,10,13$ by the cubic trace and $\operatorname{Tr}_{L_8/F}(u^{-k})=1$ for $1\le k\le7$. The correction $s^6$ cancels the sign at seven. The same subgroup argument as in §4.2 proves the equality.

In the two Tate sums take this $c$ as argument. Averaging on $1+s^7O_K$ forces units congruent to one modulo $s^7$. On these units $\lambda_K$ is trivial, so the quotient is
$$
 \lambda_K(c)^{-1}=-1.
$$
Indeed $\lambda_K(s)=1$ and $\lambda_K(1+s^6)=\lambda_\epsilon((1+u^2)^3)=-1$. This is the answer **before** normalizing $M_\epsilon$. The normalization contributes $z^{16}=(\epsilon\mathrm i)^2=-1$, giving the desired root $W(B)^8$ on both normalized rows.

### 4.4. Two short norm checks

The entries below are the norm of $1+\pi^j$ or $1+s^j$ modulo $w^3$, expressed as the exponent of $1+w$ modulo four. The first row is independent of $\delta$.

| Field | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ | $11$ | $12$ | $13$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $M/E$ of §4.2 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 |
| $K/E$ of §4.3 | 3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 2 |

Here is a reproducible finite derivation. With $q$ the uniformizer in the indicated row, expand $w$ modulo $q^{24}$. In the first case the expression is $\pi^8/(1+\pi^7+\delta\pi^8)$, and in the second it is $s^8(1+s^3)^{-1/3}$, using $-1/3\equiv5\bmod8$ for the required unit digits. The ordered binary basis $w^a q^i$, $0\le a\le2$, $0\le i\le7$, is triangular with increasing lowest degrees $8a+i$. Thus successive lowest-term subtraction computes the entries of multiplication on $1,q,\ldots,q^7$ over $\mathbf F_2[w]/(w^3)$. Taking the determinant gives the norm. This Python code uses integers as binary polynomials, with bit $i$ the coefficient at degree $i$.

~~~python
from itertools import permutations

def multiply(x,y):
    return ((x*(y&1)) ^ ((x<<1)*((y>>1)&1)) ^ ((x<<2)*((y>>2)&1))) & 7

def norm_digits(w):
    w2=sum(1<<(2*i) for i in range(12) if (w>>i)&1)
    basis=[z<<i for z in (1,w,w2) for i in range(8)]
    def coords(x):
        a=[0]*8
        for i,z in enumerate(basis):
            if (x>>i)&1:
                a[i%8] ^= 1<<(i//8)
                x ^= z
        return a
    def norm(j):
        rows=[coords((1+(1<<j))<<i) for i in range(8)]
        ans=0
        for p in permutations(range(8)):
            b=1
            for i,k in enumerate(p):
                b=multiply(rows[i][k],b)
                if not b:
                    break
            ans ^= b
        return {1:0,3:1,5:2,7:3}[ans]
    return [norm(j) for j in range(5,14)]

for delta in (0,1):
    assert norm_digits((1<<8)+(1<<15)+delta*(1<<16)+(1<<22)) == [0,0,0,0,2,0,0,0,0]
assert norm_digits((1<<8)+(1<<11)+(1<<20)+(1<<23)) == [3,0,0,0,0,2,0,0,2]
~~~

## 5. An arithmetic extension in rank

The **four-orbit construction itself** works at every rank $n=2^k\ge16$ with Swan three. This does not extend the preceding cubic table by substitution. In particular, the relative sizes of the breaks change.

Take $m=n/2$, use $H=D_n|_{T=t^3}$, $Q=\operatorname{Ind}_{L_m/F}D_2$ and $M_\epsilon=\operatorname{Ind}_{L_n/F}\lambda_\epsilon$ with $u^j=t(1+u)$ in $L_j$. The upper index calculation in §2 applies unchanged, since $1/(m-1)<3/n$ and $m(3/n)-1=1/2$. The resulting single break $3/n$ proves irreducibility and torsion one by coprimality. Both $H,Q$ are symplectic and may have root chosen to be one. The affine permutation is even for $L_n$ and the first three inverse-power traces are still one. Thus the monomial determinant and standard root in §1 stay unchanged before normalization. After the twist $z^n=\epsilon\mathrm i$, the standard root has $n$-th power $-\epsilon\mathrm i$ since the initial root is an eighth root of unity. This distinguishes the two monomial classes from each other and from the symplectic ones.

To distinguish $H,Q$ observe that for $H$ the projective quotient of wild inertia is the translation group of the explicit $D_n$ tower, of sole positive break $3/(n+1)$ after tame cubic restriction. Indeed the central digit is scalar, every nonidentity translation has a nontrivial commutator, and the projective translation equation before restriction is $y^{n^2}+y=1/v$ with $v^{n+1}=T$. On $Q$ the permutation of the $m$ inducing blocks factors through the projective wild image. This permutation has positive break $1/(m-1)$ by §2. A nonzero quotient of a group with a single positive break on its wild image has that same break by upper-numbering compatibility. But $1/(m-1)\ne 3/(n+1)$ for $n>8$. This excludes equality up to unramified twist. The collision of these break values at $n=8$ explains the usefulness of the cubic comparison there.

The same count gives exactly four inertial classes in all these ranks, each with $n$ determinant-normalized lifts. The extension here concerns the arithmetic inputs. A comparison with matrix entries requires further pair calculations.

## 6. Transport and range

The finished rank-eight and rank-three inputs above, their tensor products, the tame tests and the higher inputs of §5 have breaks below one. The length-one transfer of [Dyadic §4](Dyadic.md) and [Česnavičius–Imai §§2.4–2.11](https://arxiv.org/pdf/1504.02546#page=3) transports these entries and their roots to any field with residue field $\mathbf F_2$. I transfer the finished representations over $F$, without requiring transfer of the deeper lines on the auxiliary fields. Center normalization is unambiguous with binary residue field. All other additive characters follow by the determinant law. For rank eight and a higher rank-three Swan exponent $w\ge3$ the break $w/3$ is strictly greater than twice $3/8$, so strict Deligne–Henniart gives $W(B)^8$ against a normalized rank-eight row. The tame case gives $W(V)^3\det B(t^3)$ by the same theorem. These are arithmetic calculations. The entry count and these cubic comparisons do not imply a matrix-side correspondence on their own.
