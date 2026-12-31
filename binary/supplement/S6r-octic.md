# Swan six, the twenty octic inductions against all four quartics

30 December 2026 · Arithmetic calculation for review

**Correction to [S6-one-standard §1](S6-one-standard.md).** The printed exponents of the raw standard root differ from that file's [original calculation](s6_standard.py) at several positions. I obtain the following exponents modulo eight by a separate sum, agreeing with the original script. Each list starts at $j=0$.
$$
\begin{array}{c|rrrrrrrr}
 g=1,\ l=0&0&6&6&2&4&6&2&2\\
 g=1,\ l=1&0&4&2&4&4&4&6&4\\
 g=3&4&2&4&6
\end{array}                                                       \tag{1}
$$
The corrections do not affect any centered fourth power. I use (1) for the comparisons below.

## 1. Conventions and the eighty entries

Work over $F=\mathbf F_2((t))$ with constant-coefficient additive sign and its trace pullbacks. Use the ordinary tensor and [S6-wild §4](S6-wild.md). Put $\zeta=\exp(2\pi i/8)$, and let
$$
 H=F(u),\quad u^8=t(1+u^g),\quad X^0=\operatorname{Ind}_{H/F}\lambda,\quad X=X^0\nu_z
$$
where $\nu_z(t)=z$ is unramified. Use $\lambda(u)=1$ and the following inducing characters and centered shifts.
$$
\begin{array}{c|c|ccc|c}
 g &\text{conductor of }\lambda&\lambda(1+u)&\lambda(1+u^3)&\lambda(1+u^5)&z^8\\\hline
 1&6&\zeta^j&(-1)^l&-1&\zeta^j\\
 3&4&i^j&-1&1&-1
\end{array}
$$
Here $j$ is taken modulo eight or four respectively, and $l=0,1$ at $g=1$. Set $b=j\bmod2$, and $c=l+b\bmod2$ at $g=1$. For the tower tests choose the symplectic lifts $R_e$ of [S6-wild §2](S6-wild.md) with $W(R_e)=1$. This is possible since duality gives a sign and the unramified quadratic twist reverses it at exponent three.

Write $p=i^\epsilon$ with $\epsilon=\pm1$. Use $C_p^0$ induced from the quartic $v^4=t(1+v)$ by the line $\beta$ of conductor three with $\beta(v)=1$, $\beta(1+v)=p$. Put $C_p=C_p^0\nu_w$ with $w=\exp(-\epsilon\,2\pi i/16)$. Thus $w^4=p^{-1}$ and $W(C_p)=w$. Indeed the induction constant is $-1$ by the unramified sign of the permutation and [Deligne (1.4)–(1.5)](https://publications.ias.edu/sites/default/files/Number26.pdf#page=3) applied after subtracting the determinant and three trivial lines. The line root is $(p^{-1}-1)/\sqrt2$ by [S6q-monodrop §1](S6q-monodrop.md), and the shift contributes $w^3$.

Write $W=W(X)$, $I=W^4$, $P_e=W(X\otimes R_e)$ and $P_p=W(X\otimes C_p)$. At $g=1$ every pair Swan is 23. I obtain
$$
 \boxed{\frac{P_0^2}{W}=I^{b+2c},\qquad
        \frac{P_1}{P_0}=(-1)^c,\qquad
        \frac{P_p}{P_0}=w\,p^{-(1-l)} I^{1-2b}(-1)^{bc},\qquad
        I=\zeta^{3j}.}                                             \tag{2}
$$
At $g=3$ both tower tests have pair Swan 21 and both monomials have pair Swan 22. I obtain
$$
 \boxed{\frac{P_0^2}{W^3}=i^{bj},\qquad
        \frac{P_1}{P_0}=i^{-j},\qquad
        \frac{P_p}{W}=w^{22}i^{-j}p^{1-b},\qquad I=-1.}              \tag{3}
$$
Thus the ratio of tower values alone separates the four second octics. For other choices of the test shifts the pair roots change by the corresponding Swan powers.

For clarity, let $A$ denote the entry of (1). The actual raw exponents on $\zeta$ used before shifting $X^0$ or $C_p^0$ are
$$
\begin{array}{c|ccc}
 &X^0\otimes R_0&X^0\otimes R_1&X^0\otimes C_p^0\\\hline
 g=1 &j+4bl&j+4bl+4c&\epsilon(1+2l)+2bj\\
 g=3 & A&A-2j&A-2j+2\epsilon(1-b)
\end{array}                                                       \tag{4}
$$
The test $R_e$ already has the stated normalization. Multiply the first two roots by $z^{23}$ or $z^{21}$ respectively according to $g$, and the last by $(zw)^{23}$ or $(zw)^{22}$. With $W=z^6\zeta^A$ these give (2)–(3). I prove (4) by the line calculations below and the finite operations of [S6r_octic.py](S6r_octic.py).

## 2. The binary Tate sums

On a totally ramified field with prime $q$ write $\mathrm dt/t=q^D f(q)\,\mathrm dq$ with $f$ a unit. The conductor ideal of the trace additive character is $\mathfrak p^{-D}$. For a line $\chi$ of unit conductor $n$ record its exponents on $\zeta$ as $a_0$ on $q$ and $a_j$ on $1+q^j$, $1\le j<n$. Write $a(P)$ for the exponent on a unit $P$, computed by factoring it successively on these generators, each used zero or one times. The normalized root is
$$
 2^{-n/2}\sum_{P\in(\mathbf F_2[q]/q^n)^\times}
 \zeta^{(n+D)a_0-a(P)+4[q^{n-1}]\,(fP)} .                           \tag{5}
$$
Averaging on depth $\lceil n/2\rceil$ fixes the surviving unit modulo depth $\lfloor n/2\rfloor$ by
$$
 fP\equiv \sum_{j=\lceil n/2\rceil}^{n-1}
             (a_j/4)q^{n-1-j}\pmod{q^{\lfloor n/2\rfloor}}.
$$
There is one term for even $n$, and two terms divided by $\sqrt2$ for odd $n$. In the latter case they differ by a factor $\pm i$ and their normalized sum is the first times $\zeta^{\pm1}$.

For $H/F$ the permutation has determinant one by [S6-one-standard §1](S6-one-standard.md), so its induction constant is one by Deligne. Here $\mathrm dt/t=u^{g-1}\,\mathrm du/(1+u^g)$. Applying (5) yields (1).

## 3. The monomial tests

Put $v=u^2(1+x)$. In the compositum the equation for $x$ is
$$
 x^4(1+u^g)=u^g+u^2(1+x).
$$
At $g=1$ this is Eisenstein, so take $q=x$. At $g=3$ the leading valuation of $x$ in $u$ units is $1/2$. Take $q=x^2/u+1$, which satisfies
$$
 q^2=(x+u+u^3)/(1+u^3).
$$
Thus $q$ has valuation $1/4$, proving total ramification of degree four over $H$ here as well. The tensor is the induction from this field of the product of the norm lifts of $\lambda,\beta$. Its induction constant is one since the permutation on all pairs is orthogonal with trivial determinant. To compute the series, iterate
$$
 u=q^4(1+u)+(1+q)u^2\quad(g=1),\qquad
 x=q^2(1+u^3)+u+u^3,\quad u=x^2/(1+q)\quad(g=3)
$$
starting at $u=0$. Both recursions contract. The differential $\mathrm dt/t=\mathrm d(u^g)/(1+u^g)$ has order $D=8,12$ respectively. Indeed for $g=1$ differentiation gives $\mathrm du/\mathrm dq=u^2/(1+q^4)$ and for $g=3$ it gives $x^2/(1+q)^2$. By the conductor formula the line conductor is the ground pair Swan minus $D$, giving $15,10$ respectively. Formula (5) with the two norm maps of §6 gives the last column of (4).


## 4. A normalized tower line over binary constants

Now put $U=F(v)$ with $v^5=t$. Use the quartic $N=U(x)$ with
$$
 x^4+x=v^{-3}+e v^{-2}+1,\qquad x=\pi^{-3}.
$$
The odd pole gives total ramification of degree four, and $\pi$ is obtained by extracting the cube root of a unit after removing the valuation. With $h=\pi^4/v$ we have
$$
 h^3+e\pi^4h^2=1+\pi^9+\pi^{12},\qquad
 \mathrm dt/t=\pi^8 h^{-3}\,\mathrm d\pi .
$$
I use $R_e|_U=\operatorname{Ind}_{N/U}\mu$ with the following exponents on $\zeta$ for the prime followed by $1+\pi^j$ for $j=1,\ldots,6$. Simultaneously negating the exponents also works.
$$
\begin{array}{c|rrrrrrr}
 e&\pi&1&2&3&4&5&6\\\hline
 0&1&2&4&6&0&0&4\\
 1&7&0&0&2&0&4&4
\end{array}                                                       \tag{6}
$$

Here are the details over the binary base. Put $X=x+e v^{-2}$ and use the cyclic quartic
$$
 Y^2+Y=X,\qquad S^2+S=XY+e v^{-5}.
$$
These equations are defined over $N$. After enlarging the unramified constants the calculation of [S6p-tower §1](S6p-tower.md) identifies a faithful character of this cyclic extension with a weight of the translation plane $\mathbf F_4$ with the required central sign. Its induction from $N$ agrees on inertia with the tower by that same argument. Both are irreducible on inertia, so an unramified twist makes them agree over $U$, and this twist can be put on the inducing line. The two faithful characters give inverse restrictions to units, both inducing the same inertia representation. The conductor is seven by the jump three and the tower break $15/4$.

For the unit calculation set $g_0=e(\pi^{-4}+\pi^{-2}+\pi^{-1})$, $A_0=X+g_0^2+g_0$ and $T=e v^{-5}+Xg_0+g_0^2 A_0$. The quadratic intermediate generator $D_0=Y+g_0$ has equation $D_0^2+D_0=A_0$ and the central equation reduces to right side $A_0D_0+T$. Through the needed orders one has
$$
 A_0=\pi^{-3}+e(\pi^{-1}+1)+O(\pi^8),
 \qquad T\sim e(\pi^{-5}+\pi^{-1})\pmod{O_N}.
$$
For the latter equality substitute $h=e\pi^4+(1+\pi^9+\pi^{12})h^{-2}$ starting from one through degree nineteen and replace even poles by their square roots, as in S6p-tower §2. The symbol $\sim$ permits Artin–Schreier differences. The square of $\mu$ on units is $\operatorname{AS}(A_0)$. In particular on the first and third generators the squares are $(-1)^{1+e},-1$. The even digits follow by squaring.

For the other signs use the norm of $1+a D_0$ over $N$ as in [S6q-mixed §3](S6q-mixed.md). Its value is $(-1)$ to the residue of
$$
 \frac{(A_0+T)\,\mathrm da+T a^2\,\mathrm dA_0+
 A_0^2 a\,\mathrm da+A_0 a\,\mathrm dA_0}{1+a+a^2 A_0}.
$$
For $a=\pi^5$ this gives $\mu(1+\pi^5)=(-1)^e$. For $a=\pi^2$ the residue is one for both $e$. The norm factors through degree six are the generators with indices $1,2,3,4$ for $e=0$ and $1,2,4,5$ for $e=1$. These conditions give exactly the two inverse choices in each row of (6).

To determine the prime action, the quintic permutation of $U/F$ has unramified quadratic determinant. Frobenius permutes the four nonzero fifth-root indices in one cycle. The permutation for $N/U$ also has unramified quadratic determinant by Frobenius on $\mathbf F_4$. Thus its induction constant at conductor ideal $\mathfrak p_U$ is $-1$ by Deligne. Tame twisting gives
$$
 -W_N(\mu)=W_U(R_e|_U)=-W_F(R_e)^5=-1.
$$
The induction constant of $U/F$ has disappeared to the fourth power, by duality. The determinant condition also gives $\mu(v)=-1$. Since $h\equiv1+e\pi^4\bmod\pi^7$ has character one, $\mu(\pi)^4=-1$. In (5) at $n=7,D=8$ the exterior factor is therefore $\mu(\pi)^{-1}$. The sum without that factor gives $\zeta,\zeta^{-1}$ respectively for the displayed unit choices, determining (6).

## 5. Composing the tower with either octic

Take $K=H(s)$ with $s^5=u$. Then $K=HU$ with $v=s^8/L$, $L=(1+s^{5g})^{1/5}$. In $M=KN$ put
$$
 B=x+s^{-6}+e(s^{-4}+s^{-1}),\qquad d=24-5g .
$$
Direct substitution gives
$$
 B^4+B=s^{-24}(L^3+1)+e s^{-16}(L^2+1)+1+s^{-6}+e s^{-1}.
$$
The leading pole has order $d=19,9$ respectively. Thus $M/K$ is totally ramified quartic and one may take a prime $q$ with $B=q^{-d}$. This uses coprimality with four for the valuation and oddness for the unit extraction. The fields $K,N$ have the full compositum degree over $U$, proving
$$
 (\lambda\otimes R_e|_H)|_K=\operatorname{Ind}_{M/K}
       \big((\lambda\circ N_{M/H})(\mu\circ N_{M/N})\big).
$$
For the series write $s=q^4 S_0$ and solve
$$
 S_0^d(1+q^{3d})
   =s^{-5g}(L^3+1)+e s^{d-16}(L^2+1)+s^d+s^{d-6}+e s^{d-1}.
$$
The right side has constant one and is otherwise a positive-order series in $s$, so iteration from $S_0=1$ by taking the odd root contracts. Then
$$
 u=s^5,\qquad \pi=s^2(1+s^6q^{-d}+e s^2+e s^5)^{-1/3}.
$$
The different of $M/K$ has exponent $3(d+1)$ by the translation jump $d$ after unramified extension. On $K$ the order of $\mathrm dt/t$ is $5(g-1)+4$. Thus on $M$ the order is
$$
 D=4(5(g-1)+4)+3(d+1)=76,\ 86
$$
respectively. If the ground pair Swan is $m=23,21$, the line in the induction to $K$ has $n+D=5m$, hence $n=39,19$ respectively.

To see the precise induction sign, write $P=W_F(X^0\otimes R_e)=W_H(\lambda\otimes R_e|_H)$. The tame permutation of $K/H$ has determinant the unramified sign, so strict tame twisting gives $(-1)^m P^5$ for the root after restriction to $K$. Indeed the unramified shift exponent of the rank-four representation over $H$ is $m$ for the trace additive character, by induction. The induction constant for $M/K$ is one by Deligne since its permutation determinant is the unramified sign and $5(g-1)+4$ is even. Consequently the value of (5) is $(-1)^m P^5$.


The extraction of the fifth power is unambiguous. The representations used here have finite image. For the tower this follows also from wild irreducibility, since a Frobenius power centralizing inertia acts by a scalar and preserves the symplectic form. Any cyclotomic automorphism fixing the two-power roots fixes the normalized root construction on these representations in the sense of equivariance. Indeed use Brauer induction, the Tate sums for lines, and Deligne's formula reducing every permutation constant to its determinant sign character in characteristic two. All additive values and square roots of residue cardinalities are fixed. The wild character of $R_e$ is unchanged since wild inertia has two-power image. Hence its conjugate differs from $R_e$ by a tame line by wild irreducibility, necessarily unramified over the binary field. The determinant forces the fourth power of that line to be trivial. The standard root one forces its third power to be trivial too. Thus $R_e$ is fixed up to isomorphism. Since $\lambda$ has two-power order, $P$ is fixed as well. Formula (5) gives $P^5\in\mu_8$, so $P\in\mu_8$ by taking the automorphisms acting on the fifth roots. Raising $(-1)^m$ times the computed sum to the fifth power now gives $P$. This proves the extraction used for the first two columns of (4).

## 6. Reproducible finite calculation and scope

[S6r_octic.py](S6r_octic.py) performs the following calculation using binary polynomial arithmetic. It checks (1) and (4), then (2)–(3) for all eight centered choices of $z$.

* For a subfield prime $a$ of valuation $r$ in the field with prime $q$ and for unit conductor $m$ downstairs, write every element through $q^{r(m+1)-1}$ in the basis $q^j a^i$ with $0\le j<r$, $0\le i\le m$. Successive cancellation of the lowest bit gives the coefficients because the leading degrees are consecutive.
* The constant coefficient in the expansion of $q^r$ over the $a$ field gives $N(q)$ in characteristic two. Use its unit after dividing by $a$. For every generator $1+q^k$ needed upstairs form its multiplication matrix in the basis $1,q,\dots,q^{r-1}$ and take its determinant modulo $a^m$. The reduction modulo $a$ is triangular with unit diagonal. This computes the line values by norm pullback.
* The largest required precision in the octic and tower norm computations is $20(6+1)=140$ bits. The series are computed modulo $q^{144}$, with extra precision before divisions by powers. The differential needs at most $D+n+1=116$ bits before differentiation. In the monomial calculation 80 bits suffice. The program checks the defining equations, the differential orders and the final nontrivial unit digits. It uses both orientations of (6). It independently enumerates the entire unit sum for every conductor through nineteen occurring in the calculation, in addition to the averaging rule of §2.

This computes the arithmetic entries without any rank-eight correspondence. The finished representations and their products have breaks below one and so admit length-one transfer by [Dyadic §4](Dyadic.md). Here $j,l$ on a transported entry refer to its **equal-characteristic source**. For the first octic [S6r-transfer](S6r-transfer.md) identifies the transported $l$ with the actual digit even for odd $j$. Since $1-l=(1+b+c)\bmod2$, (2) agrees with the split formula of [S6r-five §1](S6r-five.md). For the second octic [S6p-assembly §1.1](S6p-assembly.md) needs only the parity of $j$ prior to the equal-level calculation. The tower and monomial test lifts are fixed by their standard roots. No high-conductor auxiliary Tate sum is transferred.
