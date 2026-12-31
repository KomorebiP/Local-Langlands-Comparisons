# Swan seven, the 44 octic inductions

30 December 2026 · Arithmetic calculation for review

I calculate over $F=\mathbf F_2((t))$ with constant-coefficient additive sign and trace pullbacks. Use ordinary tensors as in [S6r-octic](S6r-octic.md). This gives 44 of the 64 inertial entries predicted by [Geometry-route](Geometry-route.md) for rank eight and Swan seven.

## 1. Labels and answers

Write $\zeta=\exp(2\pi i/8)$. Put
$$
 H=F(u),\qquad u^8=t(1+u^g+h u^4),\qquad
 X^0=\operatorname{Ind}_{H/F}\lambda,\qquad X=X^0\nu_z,
$$
where $\nu_z(t)=z$ is unramified. Take $\lambda$ of unit conductor $8-g$, trivial at $u$, with
$$
 \lambda(1+u)=\zeta^j,\qquad
 \lambda(1+u^3)=i^l,\qquad
 \lambda(1+u^5)=(-1)^r .
$$
These data specify all unit values by squaring and multiplying. The centered entries $\det X(t)=1$ are as follows.

| $g$ | $h$ | $j$ | $l$ | $r$ | Families | $z^8$ | $I=W(X)^8$ |
|---:|---:|---|---|---|---:|---|---|
| 1 | 0 | $0,\ldots,7$ | $1,3$ | $0,1$ | 32 | $\zeta^j$ | $\zeta^{-j}$ |
| 3 | 0 | $1,3,5,7$ | $0,2$ | 0 | 8 | $i^l$ | $i^l$ |
| 5 | $0,1$ | $2,6$ | 0 | 0 | 4 | $1$ | $1$ |

With $W(X)=z^7\zeta^A$, the exponents $A$ of the raw standard roots are given here in increasing $j$ within the stated range, independent of $h$.
$$
\begin{array}{ccc|rrrrrrrr}
g&l&r&&&&A\\ \hline
1&1&0&7&4&5&6&3&0&1&2\\
1&1&1&7&5&3&5&7&5&3&5\\
1&3&0&1&6&7&0&5&2&3&4\\
1&3&1&1&3&5&3&1&3&5&3\\
3&0&0&7&1&7&1\\
3&2&0&2&2&6&6\\
5&0&0&7&1
\end{array}                                                       \tag{1}
$$
The eight centered shifts at each inertial class give distinct roots by coprimality.

For $Y$ one of the four quartic tests of [S6r-octic §1](S6r-octic.md), take $R_e$ symplectic with standard root one, $e=0,1$, and $C_p=C_p^0\nu_w$ with $p=\pm i$, $w=\exp(\mp2\pi i/16)$, $W(C_p)=w$. All are centered. All pair Swans are 28 by unequal levels. Write $Q_Y=W_F(X\otimes Y)/W(X)^4$. I obtain
$$
 \boxed{\begin{array}{c|cc}
 g& Q_{R_e}& Q_{C_p}\\ \hline
 1&(-1)^{1+j+r+e} &p(-1)^{1+j}\\
 3&-1&-1\\
 5&1&1
 \end{array}}                                                     \tag{2}
$$
The pair ranks are 32, the ordinary conductors are 60 and the Euler factors are one. The quotient is unchanged under all unramified shifts of $X$. Twisting the specified test by $\nu_a$ multiplies it by $a^{28}$. In [S7-matrix §1](S7-matrix.md) the two quartic rows match (2) at $(a,b,c)=(1,r,j\bmod 2)$ for $g=1$, $(0,0,1)$ for $g=3$, and $(0,0,0)$ for $g=5$.

## 2. Count and distinction of the fields

The displayed field equations are Eisenstein. Work after enlarging the unramified constants to contain $\mathbf F_8$. Write a second root as $u(1+Z)$. Its difference equation is
$$
 (1+u^g+h u^4)Z^8=u^g((1+Z)^g+1)+h u^4 Z^4.
$$
The seven nonzero roots have $u$-valuation $g/7$ by the Newton polygon. Indeed the extra term at $g=5$ has valuation $4+4g/7>g+g/7$ at this slope. Putting $Z=u^{g/7}B$ leaves seven simple initial roots of $B^7=1$. Thus adjoining $u^{1/7}$ suffices over $H$, and the denominator forces degree seven. The splitting field over enlarged constants has regular wild translations of order eight. Every nonidentity wild element changes the prime $u^{1/7}$ by valuation $1+g$ in that field. This gives a single lower jump $g$, and the permutation break on $F$ is $g/7$. The wild action is elementary abelian by the single jump. The full permutation action is affine on three binary coordinates since it normalizes this regular elementary abelian group. Its sign is trivial because translations and elementary transvections are even. Therefore $\det X^0(t)=\lambda(t)$, yielding the centering column of §1, and the induction constant is one by the characteristic-two orthogonal formula of [Deligne (1.4)–(1.5)](https://publications.ias.edu/sites/default/files/Number26.pdf#page=3).

The upper index change above the permutation jump is $a\mapsto8a-g$ into $H$, taking $7/8$ to the inducing break $7-g$. This gives pure break $7/8$ on induction. Integrality of Swan forces irreducibility. By the same argument on unramified extensions the entry is irreducible on inertia. It is also wild irreducible since the tame orbit has odd size dividing eight and a cyclic stabilizer quotient has no irreducible projective multiplicity above one.

In fact the last projective jump is
$$
 \frac78-\frac{g}{56}.
$$
To see it, write $\varpi=u^{1/7}$ and $m=7(7-g)$, the break of the lifted inducing line. For a nontrivial translation $\sigma$ we have $\sigma(\varpi)=\varpi(1+b\varpi^g+\cdots)$ with $b\ne0$. The integer $m-g$ is odd. The arguments $1+a\varpi^{m-g}$ and its translate differ by a multiplicative factor $1+ab\varpi^m$ modulo the next digit. Vary the constant $a$ to detect the nonzero final functional. At higher depths all differences are invisible. This proves that each ratio of distinct translates has break $m-g$ upstairs, corresponding to the displayed index over $F$. It is strictly above $g/7$ for all three $g$. Consequently the three $g$ groups are disjoint.

For a fixed field the eight weights at that index are distinct, and the tame subgroup of order seven in the inertia permutation quotient fixes the chosen weight and permutes the other seven transitively. Hence the inducing line on wild inertia of $H$ is recovered by the chosen letter. More explicitly, restrict to the kernel of the wild permutation action, which is wild inertia of $H$ since the splitting field over $H$ is tame after adjoining constants. The eight restricted characters remain distinct. The stabilizer in ground inertia of the chosen letter fixes only its corresponding character. This proves distinction up to unramified twists for the listed unit choices.

It remains to compare the two fields at $g=5$. The wild permutation kernel is intrinsic since the last projective group has eight distinct weights on which wild inertia acts. Equality of the induced inertia representations would imply equality of the two octic fields after adjoining the maximal tame extension $F^{\rm t}$, by taking that kernel's fixed field. But if $u'$ solves the equation with $h=1$ and $u$ that with $h=0$, the ratio $u'/u=1+Z$ has residue one and
$$
 (1+u^5)Z^8=(u')^4+(u')^5+u^5.
$$
The right side has $u$-valuation exactly four. Thus $Z$ has valuation $1/2$, impossible in $H F^{\rm t}$, whose value group in $u$ units has only odd denominators. This proves the additional two families at $h=1$, despite the equality of the two sets of test values in (1)–(2).

## 3. Quartic line tests and standards

Here is the raw phase table on $\zeta$, with the original $X^0$ and $C_p^0$ and $p=i^\epsilon$ for $\epsilon=\pm1$. Put $b_0=j\bmod2$.
$$
\begin{array}{c|cc}
 g&X^0\otimes R_e& X^0\otimes C_p^0\\ \hline
 1&4(r(1-b_0)+e)&4b_0r\\
 3&2l&2l-2\epsilon\\
 5&4&2\epsilon
\end{array}                                                       \tag{3}
$$
Subtract $4A$ from each column and include $w^{28}=p$ on the monomial tests to get (2). The large centering shift cancels. I prove (1) and (3) by the finite operations below, implemented in [S7_octic.py](S7_octic.py).

Use the binary Tate sum of [S6r-octic (5)](S6r-octic.md). In a field with prime $q$ and differential $\mathrm dt/t=q^D f(q)\,\mathrm dq$, the exponent of the prime in the exterior factor is $n+D$ for line conductor $n$. The additive sign at the unit $y$ reads the coefficient of $q^{n-1}$ in $f(q)y$. Averaging on principal units of depth $\lceil n/2\rceil$ leaves one unit when $n$ is even and two when it is odd. The standard on $H$ has $D=g-1$, $f=(1+u^g+hu^4)^{-1}$ and $n=8-g$, hence argument $u^{-7}$. This gives (1).

For the raw test $C_p^0$ use $v^4=t(1+v)$ with line $\beta(v)=1$, $\beta(1+v)=p$, $\beta(1+v^2)=-1$ of conductor three. Write $v=u^2(1+x)$, $a=u^g+h u^4$. Then
$$
 x^4(1+a)=a+u^2(1+x).
$$
At $g=1$ take $q=x$ as the equation is Eisenstein. At $g=3,5$ one has $u$-valuation $1/2$ for $x$ and $1/4$ for $q=x^2/u+1$ since $q^2=(x+a+a/u^2)/(1+a)$. Thus the compositum is totally ramified of degree 32. The raw tensor is induction of the product of the two norm lifts. The permutation on pairs is orthogonal with determinant one by the even multiplicities, so the induction constant is one. For $g=1$ solve $u=q^4(1+u)+(1+q)u^2$ by iteration. Otherwise solve
$$
 x=q^2(1+a)+a+a/u^2,\qquad u=x^2/(1+q).
$$
Both iterations contract from $u=0$. The differential $\mathrm dt/t=\mathrm da/(1+a)$ has orders $D=8,12,20$ respectively, since $\mathrm du/\mathrm dq=u^2/(1+q^4)$ for the first field and $x^2/(1+q)^2$ otherwise. The shifted exponent $n+D=28$ gives conductors $20,16,8$. Computing both norms as in §5 and applying the Tate sum gives the monomial column of (3).

## 4. The tower tests

Use [S6r-octic §§4–5](S6r-octic.md) with $v^5=t$, $U=F(v)$ and $N=U(x)$,
$$
 x^4+x=v^{-3}+e v^{-2}+1,\qquad x=\pi^{-3}.
$$
On $U$ the tower is induced from the line $\mu$ of conductor seven on $N$ with either orientation of S6r-octic (6). Take $K=H(s)$, $s^5=u$, $L=(1+s^{5g}+h s^{20})^{1/5}$. Then $v=s^8/L$, $K=HU$.

To treat the changed ramification at $g=5$, write
$$
 \begin{aligned}
 B&=x+s^{-6}+e s^{-4}+(e+h)s^{-1},\\
 C&=s^{-24}(L^3+1+h s^{20})+e s^{-16}(L^2+1)+(e+h)s^{-1}+1 .
 \end{aligned}
$$
Then $B^4+B=s^{-6}+C$. At $g=1,3$ use $Y=B$, $d=24-5g$, with leading pole $d$ in this equation. At $g=5$ the possible pole four was removed in $C$ by the term $h s^{20}$. Thus $C$ has pole order at most one. Use
$$
 Y=B^2+s^{-3},\qquad Y^4+Y=s^{-3}+C^2,\qquad B=Y^2+C,\qquad d=3 .
$$
In all cases $Y^4+Y$ has odd pole $d$. This proves total ramification of $M=NK$ of degree four over $K$, and we may choose a prime $q$ with $Y=q^{-d}$. With $s=q^4 S$, solve
$$
 S^d(1+q^{3d})=
 \begin{cases}
 s^d C+s^{d-6},&g=1,3,\\
 1+s^3 C^2,&g=5 .
 \end{cases}
$$
After extracting the odd root this contracts from $S=1$ because the right side is one plus positive powers of $s$. Recover $\pi=s^2(s^6x)^{-1/3}$ from the displayed formulas for $B$.

The different of $M/K$ has exponent $3(d+1)$ by the unique jump $d$ of the translations after adjoining unramified constants. The order of $\mathrm dt/t$ on $K$ is $5(g-1)+4$. Thus on $M$ its order is $D=4(5(g-1)+4)+3(d+1)$, respectively $76,86,108$.

Let $P=W_F(X^0\otimes R_e)=W_H(\lambda\otimes R_e|_H)$. Tame quintic restriction to $K$ gives $P^5$, since the unramified quadratic permutation sign acts at the even exponent 28. The induction constant disappears in rank four. The restricted tensor is the induction from $M$ of the product of the two norm lifts of $\lambda,\mu$. The permutation of $M/K$ has unramified quadratic determinant from Frobenius on $\mathbf F_4$, so its induction constant is one since $5(g-1)+4$ is even. The line exponent is $n+D=5\cdot28=140$, giving conductor $64,54,32$ respectively. Thus the Tate sum evaluates $P^5$. Its value lies in $\mu_8$, and the fifth-power extraction in S6r-octic §5 applies verbatim. Indeed the two-power line $\lambda$ is fixed by cyclotomic automorphisms fixing $\mu_{2^\infty}$, and the wild character, determinant and root one fix the tower as explained there. Raising the computed sum to the fifth power gives $P$. The result is the tower column of (3).

## 5. Reproducing the sums

[S7_octic.py](S7_octic.py) uses the arithmetic and Tate routines of [S6r_octic.py](S6r_octic.py). For a prime $a$ below $q$, of valuation $r$ upstairs, compute the norm of each $1+q^j$ needed in the line sum by multiplication determinant on the basis $1,q,\ldots,q^{r-1}$. The constant term of the reduction of $q^r$ gives the prime norm. To read these through unit conductor $m$ downstairs, including removal of one prime, reduce through $q^{r(m+1)}=0$ by the successive leading terms $q^j a^i$ with $0\le j<r$.

For the monomial column the two degrees are four and eight. The program retains 80 bits, enough for the two norms and the order-28 additive argument. For the tower column the two degrees are twenty and eight and the maximal required norm precision is $20(7+1)=160$. The differential requires 141 bits before differentiation. The program retains 176 with extra terms before divisions. The relevant series are checked against the field equations. Both tower orientations must give the displayed answers. In addition to the averaging rule the program checks the entire unit sums through conductor nineteen and one conductor-twenty sum.

## 6. Mixed characteristic and the actual octic labels

I transfer (2) only after finishing the computations. I explain why its labels may be read on an actual line on the displayed octic field in either characteristic.

Apply the length-one equivalence of [Dyadic §4](Dyadic.md). The octic fields match by the Eisenstein description of [Česnavičius–Imai §2.5](https://arxiv.org/pdf/1504.02546#page=4), since they have permutation breaks below one and their defining coefficients agree in $\mathfrak p_F/\mathfrak p_F^2$ after identifying the two primes. Thus the permutation representations and their roots match. Induction commutes with the quotient identification of Weil groups, since the removed group acts trivially on both the cosets and the lines at hand. The inducing break remains $7-g$ by the subgroup index change. The transported labels consequently run through all choices on each field, up to unramified value. In the following calculations I normalize this last value to one, which does not affect any of the quotients.

The standard calculation (1) holds directly on these mixed-characteristic lines. In fact $v_H(2)\ge8$ in mixed characteristic, so the unit laws coincide through the indicated conductors. The different exponent of $H/F$ is $7+g$ by differentiation. At argument $u^{-7}$, all required traces $\operatorname{Tr}_{H/F}(u^{-k})$, $0\le k\le7$, are integral with unchanged residue by Newton's identities for
$$
 Z^8+Z^{8-g}+hZ^4-t^{-1}.
$$
The additive character on the residue field is fixed. This proves (1) and the table for $I$ over either field, giving in particular equality of the actual and transferred $j$ at $g=1$. For $g=3,5$ formula (2) needs no further digits.

To recover the bit $r$ at $g=1$, use the two cubic tests $L(v)$ of [S6p-assembly §1.1](S6p-assembly.md), induced from $w_0^3=t$ by the line $\xi$ with $\xi(w_0)=-1$, $\xi(1+w_0)=v=\pm i$ of conductor three. Its labels transfer as shown there. For this first field the [cubic sums](S7_lower_octic.py) give
$$
 W(X\otimes L(v))/W(X)^3=v(-1)^r .                                \tag{4}
$$
Here is a direct check of compatibility at the actual digits. The composite is $M=H(s)$, $s^3=u$, $w_0=s^8/(1+s^3)^{1/3}$, totally ramified of degree 24. Its permutation is the tensor of the two field permutations and therefore transfers with its induction constant, one by Deligne in equal characteristic. The inducing line is the product of the norm lifts. Its unit conductor is nineteen by the tame index change from six for $\lambda$, since the other line has smaller break. The trace additive conductor has exponent $-2$. Thus the Tate argument is $s^{-21}$.

The two unit norms are computed by multiplication determinants modulo $u^7,w_0^3$, respectively. The ring modulo $s^{24}$ is $\mathbf F_2[s]/(s^{24})$ in either characteristic with $u,w_0$ as displayed, enough for both norms. On the prime, $N_{M/H}(s)=u$ and $N_{M/F(w_0)}(s)=-w_0$ by cubing and $N_{H/F}(u)=-t$. There are no nontrivial cube roots of unity in $F(w_0)$, and $\xi(-1)=1$. The additive signs come from tracing powers of $s$ first to $H$. Only multiples of three survive, with trace $3u^a$ for $s^{3a}$. The remaining traces use precisely the Newton bounds above. This proves that the equal-characteristic calculation (4) applies directly with the actual bit $r$. By transfer of the completed cubic factors, this bit is preserved. Thus both digits required at $g=1$ in (2) agree with their actual mixed-characteristic readings.
