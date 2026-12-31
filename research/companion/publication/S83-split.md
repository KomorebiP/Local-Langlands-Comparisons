# A full unramified line against a quadratic of Swan three

30 December 2026 · Direct argument for review

We use geometric reciprocity and the local inputs of [Through-seven](../supplement/Through-seven.md), in particular the rank-two standard comparison and [Ueda Q, Theorem 25.2.21](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf#page=1415) over intermediate fields. Let $F$ have any finite residue field $k$ of characteristic two. Use a prime $t$ and an additive character of conductor ideal $\mathfrak p_F$ inducing the absolute trace sign $\epsilon_k$, with trace pullbacks. Write $[z]$ for the multiplicative lift and $\xi_z$ for the line trivial on $t$ and the residue roots and given by $\xi_z(1+tx)=\psi([z]x)$. This includes $\xi_0=1$. We use unitary lifts and restore unramified shifts by the conductor.

Let $Y$ be irreducible of rank two, Swan three, and let $S$ be the **ordinary** parameter of its assigned split type. Put
$$
 p=\operatorname{tr} S,\quad v=\det S,\quad
 p_0=\overline{tp},\quad V=\overline{t^3v}\ne0,\quad
 T_Y(z)=W_F(Y\xi_z)/W_F(Y).
$$
Let $E/F$ be unramified of degree $r=2^h$, $h\ge1$. Take a digit $d\in k_E$ of exact degree $r$ and a tame line $\tau$ on $E$. Take $X=\operatorname{Ind}_{E/F}(\xi_d\tau)$ and the multiplicity-one type $\Pi_X$ of [S8-outer §1](S8-outer.md), with scalar prime action $(-1)^{r-1}\tau(t)$. Write
$$
      \prod_{\sigma\in\operatorname{Gal}(k_E/k)}(1+d^\sigma T)
        =1+a_1 T+a_2 T^2+a_3 T^3+\cdots,
$$
using zero for absent coefficients. We obtain
$$
 \boxed{\displaystyle
 \frac{W_F(X\otimes Y)}{W_F(Y)^r}
   =\frac{W_F(\Pi_X\times\Pi_Y)}{W_F(\Pi_Y)^r}
   =(-1)^{r-1}\tau(v)^{-1} T_Y(a_1)\,
       \epsilon_k\!\left(\frac{(p_0+a_1)a_2+a_3}{V}\right).}       \tag{1}
$$
Here $\tau(v)$ means evaluation on the ground element in $E^\times$. For $r=8$ this gives all full-degree rows against these tests. For binary $k$, $V=1$. The split calculation works for arbitrary degree with regular digit. On the arithmetic side we prove the extension identity through successive quadratic steps.

## 1. The quadratic field data

Use the odd-index minimal type of the rank-two partner with parameter field $K=F[S]$, order of period two and radical $\mathfrak P$. Thus $v_F(p)\ge-1$, $v_F(v)=-3$ and $S$ translates the chain by $-3$ integer steps. The extended type is a character on $K^\times(1+\mathfrak P^2)$, given on the second group by $1+Z\mapsto\psi_F(\operatorname{tr}(SZ))$. Write $\ell$ for its field character. These are the minimal type facts used in [S5-Q4 §3](../supplement/S5-Q4.md). Trace and norm on a field line can always be read by multiplication matrices.

For $A=[z]/t$, $z\in k$, and $\eta=\xi_z\chi$ with $\chi$ tame, the rank-two standard comparison gives
$$
 \frac{W_F(Y\eta)}{W_F(Y)}
    =\psi_F(2A)\,\ell(1+A/S)^{-1}\eta(v+pA+A^2)^{-1}.            \tag{2}
$$
Indeed use the Godement–Jacquet calculation of [Standard §1](../supplement/Standard.md) with the inverse strict character for $S+A$ on $1+\mathfrak P^2$. A determinant twist on that group adds the scalar $A$ since its quadratic term has valuation at least two. The direct integral is positive. The Fourier support is
$$
       S+A+\mathfrak P^{-1}=(S+A)(1+\mathfrak P^2).
$$
There the inverse coefficient cancels the strict phase and the constant has phase $\psi_F(\operatorname{tr}(S+A))\ell(S+A)^{-1}\eta(\det(S+A))^{-1}$. Dividing by the untwisted answer proves (2). In particular a tame twist alone gives $\chi(v)^{-1}$.

## 2. The split pair

For this section $r>1$ is arbitrary, $d$ has degree $r$, $A=[d]/t$ on $E$ and $\lambda=\xi_d\tau$. The unramified one-copy type has field action $(-1)^{(r-1)v_E(\cdot)}\lambda$ and the strict trace action on $1+tM_r(\mathcal O_F)$. For $r=2$ it agrees with the supplied smaller partner by the wild-degree-one prescription of [Ueda R §§17.4–5](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=101). Here the scalar origin has residue label one, the quadratic residue character is trivial, and the center fixes the prime sign.

Write $D=-S$ for the dual second parameter. At scalar separation $y=3/2$ the powers frames have weights $-3i/2$. The first graded relation is nilpotent, the second has nonzero constant term, so they are coprime. **Every weak rectangular entry is strict.** Its shift is in $\tfrac12\mathbf Z$ and the dividing value is $3/4$. Thus in [R (7.12)–(7.13)](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=41) both graph increments act by strict characters. Their traces cancel the graph phase by cyclicity, since the quadratic error has shift at least $2>3/2$. This is cancellation for each pair separately, without requiring the first companion difference to be negligible on the entire graph.

Explicitly, the ordinary phase is
$$
 \psi_F(2\operatorname{tr}_F A+r\operatorname{tr}_F S)\,
 \Lambda_X(P_{-S}(A))^{-1}\ell(P_{-A}(S))^{-1}.                 \tag{3}
$$
Here $P$ is monic characteristic polynomial. The subleading frame terms give the trace phase. In the reverse translation $P_A(-S)=(-1)^rP_{-A}(S)$ and the central sign cancels the exterior sign of (7.9). The dual type uses $\ell^{-1}$. Both translations preserve the initial inducing spaces and commute with the successive projectors, which preserve unshifted Whittaker values by (7.4). Positive volumes disappear on taking phases. These full lines require no multiplicity argument.

Now $P_{-S}(A)=v+pA+A^2$ has $E$-valuation $-3$, and $P_{-A}(S)=S^r N_{KE/K}(1+A/S)$. Here $KE$ is the unramified extension of $K$ by extending constants. The standard phase on the second type is $\psi_F(p)\ell(S)^{-1}$ by §1. Consequently (3) divided by that phase to the $r$th power becomes
$$
 (-1)^{r-1}\psi_E(2A)\,
     \lambda(v+pA+A^2)^{-1}\ell\big(N_{KE/K}(1+A/S)\big)^{-1}.   \tag{4}
$$

## 3. Transport along an unramified quadratic

For any unramified quadratic $L/F$ let $Y_L$ be the restriction. This remains irreducible by Swan integrality, since it still has pure level $3/2$. Use the supplied rank-two map over $L$. We claim one may keep $S$ itself in the powers frame and use
$$
                  \ell_L|_{U^1_{KL}}
             =(\ell\circ N_{KL/K})|_{U^1_{KL}}.                 \tag{5}
$$
This assertion concerns principal units. It follows from two lower-rank comparisons.

**Common strict character.** Start from a parameter $S'$ of $Y_L$, with trace $p'$ and determinant $v'$. The centers on $1+t\mathcal O_L$ imply $p'-p\in\mathcal O_L$, since $\det Y_L=(\det Y)\circ N_{L/F}$ and the norm there agrees to first order with trace. For any tame line $\chi$ over $L$,
$$
 \chi(v')^{-1}
   =\frac{W_L(Y_L\chi)}{W_L(Y_L)}
   =\frac{W_F(Y\otimes\operatorname{Ind}_{L/F}\chi)}
          {W_F(Y\otimes\operatorname{Ind}_{L/F}1)}
   =\chi(v)^{-1}.
$$
The first equality uses (2) over $L$. For the last, the induced virtual difference is tame of rank zero with determinant $\chi|_{F^\times}$. Subtract $\chi|_{F^\times}-1$ and use [Deligne–Henniart 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) with trivial determinant, then (2) over $F$. Thus $v'/v\in U_L^1$.

In companion frames of weights $0,-3/2$ the last-column difference has shift at least $-1/2$ in ground units, since $v_L(v'-v)\ge-2$ and $v_L(p'-p)\ge0$. The powers frames realize the same chain because the two weights are distinct modulo one. In integer radical indices $S'-S\in\mathfrak P_L^{-1}$, so the strict characters on $1+\mathfrak P_L^2$ coincide. The field primes $t^2S',t^2S$ agree modulo $\mathfrak P_L^3$. Consequently the original extended type group and the one written with $S$ coincide. Indeed each is generated by the residue roots of $L$, a field prime, the principal field units and $1+\mathfrak P_L^2$. The primes differ multiplicatively by a member of that last subgroup and each principal-unit quotient at depth one is represented by $1+x t^2 S$ or $1+x t^2 S'$ with $x\in\mathcal O_L$. This justifies using the same parameter $S$ in (2) over $L$. Denote the restriction of this character to $(KL)^\times$ by $\ell_L$.

**The remaining digit.** For $z\in k_L-k$ apply the supplied two-by-two comparison over $F$ to $Y$ against $\operatorname{Ind}_{L/F}\xi_z$. Formula (4) applies with $r=2,\tau=1$, and its sign is minus. By induction in dimension zero the arithmetic quotient relative to the untwisted induction is $W_L(Y_L\xi_z)/W_L(Y_L)$. The untwisted induction has root $-W_F(Y)^2$ after tensoring by $Y$, since the unramified quadratic shift exponent is three. The two minus signs cancel. Comparing with (2) on $L$ leaves
$$
        \ell_L(1+[z]/(t S))
       =\ell(N_{KL/K}(1+[z]/(t S))).                            \tag{6}
$$
For $z\in k$ use the direct sum of the two unramified translates of $\xi_z$ in the induction. The arithmetic quotient is the square of (2) over $F$, yielding (6) since the norm is squaring on ground units.

On $U^2_{KL}$ the two characters agree by the common strict action. Indeed the norm linearizes there for this comparison because products of two increments have depth at least four and multiplication by $S$ loses only three. Compatibility of the traces follows from the multiplication matrices. Since $Z=1/(tS)$ is a field prime, the arguments in (6) exhaust the first principal digit, proving (5). The procedure applies again over $L$ with this same $S$. Iteration proves (5) over $E/F$ of degree $2^h$ by norm transitivity.

This order of proof matters for small residue fields. In particular the three nonzero scalar digits over $\mathbf F_4$ cannot generate all unit polynomials modulo $T^4$ even modulo squares, a quotient of binary dimension four. The center and tame variation first determine the common strict action. What remains is a character on one additive residue digit, which (6) reads completely.

## 4. The arithmetic comparison and the first three coefficients

By induction in dimension zero and the unramified permutation decomposition,
$$
 \frac{W_F(X\otimes Y)}{W_F(Y)^r}
       =(-1)^{r-1}\frac{W_E(Y_E\lambda)}{W_E(Y_E)}.
$$
The sign uses the shift exponent three and the product of the $r$ unramified characters. Apply (2) over $E$ and then (5) to get (4).

To express (4) on the ground field, let $z=a_1$ and compare its factors with (2) for $\xi_z$. The trace phase agrees since $\operatorname{Tr}_{E/F}[d]-[z]\in t\mathcal O_F$ and $2\in\mathfrak p_F$. Also $\xi_d(v)=\xi_z(v)$ by the common first principal digit of the ground element after removing its prime and residue lift. The tame part on $v+pA+A^2$ contributes just $\tau(v)$. The nonconstant term of its wild evaluation is
$$
 \xi_d(1+(pA+A^2)/v)
        =\epsilon_{k_E}((p_0d^2+d^3)/V).
$$
By Newton's formulas $\operatorname{Tr}(d^2)=z^2$ and $\operatorname{Tr}(d^3)=z^3+za_2+a_3$, so its quotient against the corresponding ground term gives $\epsilon_k((za_2+a_3)/V)$.

Finally, in $N_{KE/K}(1+[d]Z)$ the first three coefficients reduce to $z,a_2,a_3$. The strict character is trivial on $U_K^3$. Indeed for a coefficient $x\in\mathcal O_F$ one has
$$
    \operatorname{tr}(S x Z^3)
       =x t^{-3}\big((p/v)^2-2/v\big)\in\mathfrak p_F ,
$$
and all higher digits are invisible. Thus an error of a full $t$ in the coefficient of $Z$ is immaterial. Relative to $1+[z]Z$ the only remaining term is $a_2 Z^2$, giving the sign $\epsilon_k(p_0a_2/V)$ since $\operatorname{tr}(SZ^2)=t^{-2}p/v$. Multiplying the factors proves (1). The levels are unequal, the Euler factors are one, the pair Swan is $3r$ and the ordinary conductor is $5r$.
