# The 44 octic rows against every test above level one

30 December 2026 · Local arithmetic argument for review

Let $F=\mathbf Q_2$ and let $X$ be any of the 44 centered octic inductions of [S7-wild §§1–2](S7-wild.md), with the actual mixed-characteristic labels of [S7-octic](S7-octic.md). For every irreducible Weil test $Y$ of rank at most four and break $y>1$, I obtain
$$
                 W_F(X\otimes Y)=W_F(Y)^8 .                         \tag{1}
$$
This includes both fields at $g=5$. I use the smaller test only on the arithmetic side. In particular there is no input from the rank-eight correspondence. The cubic tests at $4/3$ and $5/3$ give a second check on [S7q-cubic](S7q-cubic.md).

Write $x=7/8$, $s=g/7$, $g\in\{1,3,5\}$. The octic field $L/F$ has permutation representation $P$ of determinant one. Its inertia image is the semidirect product of the regular translations $A=\mathbf F_2^3$ by a cyclic complement of order seven transitive on $A-\{0\}$. The wild group has just one jump $s$. These are also immediate from the mixed field equations $u^8=2(1+u^g+h u^4)$ by the difference argument in [S7-wild §2](S7-wild.md). The middle binomial terms of $(1+Z)^8$ are strictly above the edge of relative slope $g/7$, since $v_L(2)=8$, and the seven initial nonzero roots are simple. Thus adjoining a seventh root of $u$ and unramified constants of degree three splits the polynomial. The tame order seven acts faithfully because this is the splitting field on the eight letters. Write $X=\operatorname{Ind}_{L/F}\lambda$, absorbing the centering twist. The line has break $7-g$ and $\lambda|_{F^\times}=1$ by the induction determinant.

Use additive characters of conductor ideal $\mathfrak p$ on a ground field and trace pullbacks. For an extension $D/C$ write
$$
 \kappa_{D/C}=v_D(\mathfrak D_{D/C})+1-e(D/C).
$$
Then $\psi_D$ has conductor ideal of exponent $1-\kappa_{D/C}$ if $\psi_C$ is normalized. Write $\Psi_{D/C}$ for upper index change. Above the last permutation jump it equals $a\mapsto e(D/C)a-\kappa_{D/C}$. I use [Deligne–Henniart §§2,4](https://publications.ias.edu/sites/default/files/Number43.pdf#page=13) (DH), in particular 4.2 for two-power order of the normalized quotient, and 4.6 for the strict inequality. Unramified shifts of $Y$ cancel by the equal Swan exponents, so finite-image lifts suffice.

## 1. Induction and the octic norm

By strict twisting $y>7/4$ is immediate. At $y=7/4$ the endpoint argument of [S5-Hc §5](S5-Hc.md) applies with $(5/8,5/4)$ replaced by $(7/8,7/4)$. Indeed the rank is four, the last group acts by scalars by wild irreducibility, and central Brauer induction uses only fields with last permutation jump strictly below $7/4$. All are wild by integrality of the line break. Convexity with a strict slope change gives $2\Psi(7/8)<\Psi(7/4)$ in each field. The four remaining levels by integrality are
$$
                        5/4,\quad 4/3,\quad 3/2,\quad 5/3 .
$$

In §§4–5 I reduce the tests to lines $\nu$ over fields $N/F$ with $e=e(N/F)$ having odd part $1,3$ or $5$ and two-part at most four. All permutation jumps of $N/F$ are below $y$. The break of $\nu$ is
$$
 b=\Psi_{N/F}(y)=ey-\kappa_{N/F},\qquad
 x_N=\Psi_{N/F}(x),\qquad j=\Psi_{N/F}(s).
$$
The required identity over $N$ is $W_N(X_N\nu)=W_N(\nu)^8$, writing subscripts for restriction. If $2x_N<b$ it follows by strict twisting. In general put $M=NL$. Then $M/N$ is totally ramified of degree eight, again with wild translations $A$ of sole jump $j$. Indeed inertia over $N$ still has the order-seven action since $7\nmid e$. At each positive upper index up to $s$ the image of the intersection with $W_N$ in $A$ has index dividing the two-part of $e$ by normality of the upper group in inertia. Hence it is nonzero, and is the whole group by the order-seven action. The index change gives the assertion. In particular $M$ is a field of degree $8[N:F]$ over $F$, and
$$
 \kappa_{M/N}=7j,\qquad B=8b-7j,\qquad a=8x_N-7j .
$$
The break of $\nu_M$ is $B$, and that of $\lambda_M$ is at most $a$ by transitivity of upper index change. The determinant gives $\lambda_M|_{N^\times}=1$. Induction in dimension zero yields
$$
 \frac{W_N(X_N\nu)}{W_N(\nu)^8}
 =\frac{W_N(P_N\nu)}{W_N(\nu)^8}
       \frac{W_M(\nu_M\lambda_M)}{W_M(\nu_M)}.                      \tag{2}
$$

Here is a norm estimate used twice below. For $z\in M$ of valuation $l$ let $E_i(z)$ be the $i$th elementary sum of its eight conjugates over $N$. Then
$$
 v_N(E_i(z))\ \ge
 \left\lceil \frac{il+(8-\gcd(i,8))j}{8}\right\rceil.             \tag{3}
$$
Indeed pass to the tame field $T/N$ in the splitting field cutting out $A$. It has ramification index seven and odd degree. Now $MT/T$ is Galois of group $A$ with jump $7j$. In the expansion by subsets each translation orbit has stabilizer of order $d\mid\gcd(i,8)$ since it acts freely on the letters. Its sum is the trace of the subset product from degree $8/d$, of sole jump $7j$ if nontrivial. In the latter field the product has valuation at least $7il/d$. The trace ideal estimate with different $(8/d-1)(7j+1)$ gives $T$-valuation at least
$$
               \left\lceil 7(il+(8-d)j)/8\right\rceil .
$$
Adding and descending proves (3), including the full subset.

Let $C$ linearize $\nu$ on depth $\lfloor b/2\rfloor+1$ for the additive character on $N$, meaning $\nu(1+z)=\psi_N(Cz)$ there. Then $C$ linearizes $\nu_M$ at every integral depth
$$
                            l>4b-3j .                              \tag{4}
$$
Indeed (3) gives trace of depth strictly above $b/2$ and all higher sums of depth strictly above $b$, since $j<b$. The valuation is correct by transitivity of the different. This bound also handles nonintegral $j$.

## 2. The permutation quotient

The first factor in (2) is one. If $2j<b$ this is strict twisting. In the other cases convexity still gives
$$
                    j/b\le s/y\le 4/7<2/3 .
$$
Pass to $T$ as above. A tame extension of odd degree raises the quotient to that degree. Indeed apply induction and strict twisting by its tame permutation minus its degree. The determinant of an odd-degree tame permutation is unramified since inertia has odd order, and the Swan exponents agree. The same descent applies for $X$ against $Y$ below. By DH 4.2 it suffices to prove the identity upstairs.

Over $T$ the permutation is a sum of eight quadratic characters including the trivial one, the binary space $A^\vee$. Write $\gamma=\nu_T$, $p=7b$, $q=7j$, $k=p-q$. The seven nontrivial characters have break $q$. We have $2q\ge p$, $3k>p$, $2k>q$ and $v_T(2)\ge 3p/5$ since $b\le ey$ and $y\le5/3$. In the present non-strict range $y\le 10/7$ by $2s\ge y$, so in fact $v_T(2)\ge7p/10$ and $v_T(2)+k>p$.

Use a linearizer $D$ of $\gamma$ on depth $\lfloor p/2\rfloor+1$. For each $\theta\in A^\vee$ choose $h_\theta$ of depth at least $k$ with
$$
               \theta(1+z)=\psi_T(Dh_\theta z)
                    \qquad (v_T(z)\ge k).
$$
This is possible by additive duality since $2k>q$. Choose the shifts for a basis, and use subset sums for all eight. In the Tate sum at $D$, averaging over depth $q+1$ restricts the units to $1+\mathfrak p_T^k$ both with and without $\theta$. Substitute $(1+h_\theta)(1+z)$ for $1+z$ in the twisted sum. The cross term cancels $\theta(1+z)^{-1}$, giving the quotient
$$
     \theta(D^{-1})\,\gamma(1+h_\theta)^{-1}
         \theta(1+h_\theta)^{-1}\psi_T(Dh_\theta).
$$
The product of these expressions over the eight choices is one. The exterior product is trivial, and each basis shift occurs four times in the additive factor. The signs $\theta(1+h_\theta)$ are a quadratic function of the three bits since $2k>q$, so their product is one. Modulo depth $p+1$, each $1+h_\theta$ is the product of the selected $1+h_i$ divided by the selected pair factors $1+h_i h_{i'}$, since $3k>p$. Each single occurs four times and each pair twice. Their corresponding powers are trivial modulo depth $p+1$ by $v_T(2)+k>p$ and $3k>p$. This proves the permutation claim also for $g=5$.

## 3. The line quotient and a single shift

If
$$
                           2x_N-b<3j/4,                            \tag{5}
$$
the second factor in (2) is one directly. Indeed $a<4(b-j)$, hence at $l=\lfloor 4b-3j\rfloor+1$ we have $a<B+1-l$ and $l>B/2$. In both Tate sums with argument $C$ of (4), averaging on depth $l$ restricts the units to depth $B+1-l$ around one. The twist on these units is trivial, and $\lambda_M(C^{-1})=1$.

Suppose now that (5) fails and **all permutation jumps of $N/F$ precede $x$**. We can use the trace of the ground additive character throughout. Take $C$ as above and take $D\in L$ linearizing $\lambda$ on depth $\lfloor(7-g)/2\rfloor+1$. Their valuations in ground units are $-y$ and $-7/8$ respectively. Set
$$
                     h=D/C,\qquad k=v_M(h)=8e(y-x)=B-a .
$$
I also need $a+1>4b-3j$, so that $C$ linearizes $\nu_M$ at depth $a+1$. Here is the entire numerical check using the index changes in §§4–5. I include all cases with $2x_N\ge b$ and permutation jumps preceding $x$. The last column lists exactly the $g$ where (5) fails. With $r=2x_N-b$ this means $4r\ge3j$, while the extra inequality to check in that column is $4r+1>4j$.

| $e$ | $y$ | $x_N$ | $b$ | $7j$ for $g=1,3,5$ | $g$ requiring the shift |
|---|---|---|---|---|---|
| 3 | $4/3$ | $21/8$ | 4 | $3,9,15$ | $1,3$ |
| 3 | $5/3$ | $21/8$ | 5 | $3,9,15$ | none |
| 4 | $5/4$ | $5/2$ | 4 | $1,5,13$ | $1,3$ |
| 4 | $5/4$ | $3/2$ | 3 | $1,3,6$ | none |
| 4 | $3/2$ | $5/2$ | 5 | $1,5,13$ | none |
| 6 | $3/2$ | $17/4$ | 8 | $3,11,23$ | $1$ |
| 12 | $5/4$ | $15/2$ | 12 | $3,15,39$ | $1,3$ |
| 12 | $5/4$ | $11/2$ | 10 | $3,11,25$ | $1$ |
| 12 | $3/2$ | $15/2$ | 15 | $3,15,39$ | none |
| 20 | $5/4$ | $29/2$ | 22 | $5,39,79$ | $1,3$ |
| 20 | $5/4$ | $17/2$ | 16 | $5,15,37$ | $1$ |
| 20 | $3/2$ | $29/2$ | 27 | $5,39,79$ | $1$ |

I claim $D$ linearizes $\lambda_M$ at depth $k$. In fact $e(M/L)=e$, and $k/e=8y-7\ge3$. At $y>5/4$ the trace from depth $k$ to $L$ has depth at least four and the higher norm terms all have depth strictly above six. At $y=5/4$ one has $4\mid e$ by integrality of $ey$. Thus $M/L$ is wild, and the trace ideal has depth at least $\lceil(k+\kappa_{M/L})/e\rceil\ge4$. Only the second elementary sum can meet depth six. It vanishes there because an element of depth $3e$ is an $L$-prime cubed times an integral element. The residues of that element's conjugates each occur with multiplicity divisible by four in the multiset indexed by embeddings. The degree-two coefficient of the product of linear factors is therefore zero in residue characteristic two. This proves the claim at equality as well. In all cases $2k>a$, for $a=8ex-\kappa_{M/F}$ and at $y=5/4$ one has $\kappa_{M/F}=eg+\kappa_{M/L}>e$.

Use argument $C$ in both sums. Averaging over depth $a+1$ confines the units to $1+\mathfrak p_M^k$ in both. The reasoning is the same as in §2, using $\lambda_M(1+z)=\psi_M(Dz)$ at depth $k$. Translation by $1+h$ gives
$$
 \frac{W_M(\nu_M\lambda_M)}{W_M(\nu_M)}
       =\nu_M(1+h)^{-1}\lambda_M(1+h)^{-1}\psi_M(D),              \tag{6}
$$
as the exterior factor is one. Here $k\le a+1$ follows from $a+1>4b-3j>B/2$ and integrality.

Both norms in (6) are controlled over the original fields without knowing the line digits.

* In the norm to $L$, the coefficient of $D^i$ is the elementary sum of the conjugates of $C^{-1}$ over $F$, of $F$-valuation at least $\lceil iy\rceil\ge i+1$. Its product with $D^i$ has $L$-valuation at least $8(i+1)-7i>7-g$, so $\lambda_M(1+h)=1$.
* In the norm to $N$, the coefficient of $C^{-i}$ is the elementary sum of the conjugates of $D$ over $F$, of valuation at least $-\lfloor7i/8\rfloor=1-i$ for $1\le i\le8$. Thus the terms for $i\ge2$ have $N$-valuation at least $e(iy+1-i)>ey\ge b$. The linear term has depth at least $ey\ge b$. Consequently $\nu_M(1+h)=\psi_N(C\operatorname{Tr}_{M/N} h)=\psi_M(D)$.

This proves the line quotient. The only hypotheses on the inducing line used in §3 were the break and the trivial restriction to the ground field.

## 4. Passing to smaller tests

I spell out the reductions, adapting [S6p-upper-one §§1.2–1.3](S6p-upper-one.md). The arguments of §§1–3 apply unchanged over a finite extension of $\mathbf Q_2$ if the octic data have the same permutation inertia, jump, line break and trivial determinant, and the permutation splitting field still has odd residue degree. In particular one may take an unramified base change or a ramified quadratic of jump one over such a base. Indeed the index change is the identity through $x$ in these cases. The argument with the inertia index in §1 gives the same octic permutation data. The image at the last group of $X$ is unchanged. In the ramified quadratic case one can multiply any element at index $x$ by one at index one to enter the quadratic subgroup, because the latter index maps onto the quadratic quotient and acts trivially on $X$. The line break follows from induction. The new permutation closure lies in the compositum with the old closure, with the same inertia image, so the odd residue degree is retained.

For the cubics take the inducing line over the totally ramified tame cubic as in [S7q-cubic §1](S7q-cubic.md). There are no positive permutation jumps. Induction in dimension zero and §§1–3 give (1).

For the ranks two and four first remove any unramified induction by the same dimension-zero identity. The remaining irreducible test on inertia is irreducible on wild inertia because the tame orbit has odd order dividing a power of two and the cyclic stabilizer quotient admits no nontrivial projective multiplicity. The last group acts by scalars, since its wild image is central. All permutation jumps of any inducing system are therefore strictly below the test break. These statements continue to hold after unramified or tame base change preserving wild inertia. In using an odd-degree tame base change, including an odd unramified extension, the quotient becomes the corresponding odd power as in §2, so DH 4.2 permits descent.

If a rank-four test is induced in two blocks from a quadratic, that quadratic has break one. Over it the inducing rank-two test has break $2y-1$ and the octic data persist as above. At $y=3/2$ this is strict twisting. At $5/4$ it is exactly the rank-two problem at $3/2$ treated below. This reduction also applies if the blocks arise only after an odd unramified extension.

If the test admits a line system of degree four but no two-block system, its permutation group is $A_4$ or $S_4$ with the wild translations a regular four-group. It has a single jump $d/3$ by integrality of the Swan number of the augmentation. Here $1\le d<3y$. For $d=1,2$ this precedes $x$, and §§1–3 apply. For $d\ge3$ we have $x_N=x$ and $b=4y-d\ge2$ for the possible $y=5/4,3/2$, so strict twisting applies. In rank two any line induction without tame base change uses a quadratic of jump one and again $x_N=x$, $b=2$.

It remains to explain how to obtain enough line inductions in the other cases. For the finite wild image $G$ any noncentral characteristic abelian subgroup would already give one of the preceding systems via its simultaneous eigenspaces. Otherwise the argument of [S6p-upper-one §1.2](S6p-upper-one.md) gives
$$
 V=G/Z(G)\simeq\mathbf F_2^{2r},\qquad [G,G]=\{1,-1\},
                 \qquad \dim Y=2^r,\quad r=1,2 ,
$$
with the nondegenerate alternating commutator pairing. For clarity, nilpotency class at least three would give a noncentral characteristic abelian penultimate lower central subgroup. In class two the trace vanishes off the center by conjugation, so the projective order is $(\dim Y)^2$. The pairing into the cyclic scalar center is perfect. In order at most sixteen a non-elementary such space can only be a pair of cyclic groups of order four, but then the subgroup generated by the squares is abelian, characteristic and noncentral.

The tame action has odd order $c\in\{1,3\}$ in rank two or $c\in\{1,3,5\}$ in rank four, by the symplectic groups on $V$. Its order equals the order of the odd tame complement in projective inertia. Indeed an automorphism trivial on $V$ and on the center differs from the identity by a homomorphism $V\to Z(G)$, a two-group ambiguity, and the centralizer of $G$ acts by scalars.

If $V$ has a nonzero tame fixed subspace, Frobenius fixes a nonzero vector there after an odd unramified extension, since one may kill the odd part of its order and a two-elementary vector space has a fixed vector for any operator of two-power order. The inverse image of the resulting line in $G$ is abelian and normal in the Weil image. Its weights give two blocks since the line modulo the center has order two and acts nonscalarly. This is a case already settled, reducing rank four to rank two if necessary.

## 5. The tame action without fixed vectors

Take the totally ramified tame extension of degree $c=3$ or $5$, followed if necessary by an odd unramified extension killing the odd part of the projective residue degree. Call the result $T_0$. The projective image over it is a two-group. The finite image is then a product of a Sylow two-subgroup with central odd scalars. Thus the test is induced from a line over a field $N/T_0$ of degree two or four, by monomiality of finite two-groups. Equivalently induce recursively from weight stabilizers of abelian normal subgroups obtained using the second center, passing to the faithful quotient at each step. Wild transitivity makes the extension totally ramified. The permutation action factors through the projective image, so there is a tower of one or two ramified quadratic steps. For a quadratic jump $d$ the index change is $f_d(z)=z+\max(0,z-d)$. A quadratic jump strictly below twice the absolute ramification index is odd by squaring units on the last visible digit.

In rank two the sole case is $y=3/2$, $c=3$. The starting pair over $T_0$ is $(21/8,9/2)$, and the quadratic jump is one or three. At one it precedes $21/8$ so §§1–3 apply. At three the pair becomes $(21/8,6)$ giving strict comparison. This proves the rank-two assertion over all ground fields needed in §4.

In rank four at $c=5$ the tame action on $V$ is irreducible, so the wild projective image has a single positive jump $d$ over $T_0$, also the jump of the quartic permutation. It is an integer by abelianity of $V$ after unramified extension, and odd since $d<5y<10$. When $d=1,3$ it precedes $35/8$ and §§1–3 apply. At $d=5$ the possible $b=20y-3d$ are ten and fifteen, and at $d=7$ only $b=9$ occurs. These all strictly exceed $2x_N=35/4$.

For $c=3$ I need one restriction on the jumps. **There is no jump at three in the projective wild image over $T_0$.** Indeed after a further unramified extension for this filtration calculation only, the projective image there is the elementary abelian group $V$. The constants can be enlarged so that the tame cubic is cyclic and chosen as a cubic root of a ground prime. The grade at three is a quotient of the third principal unit group modulo the fourth by local reciprocity and its compatibility with ramification. The cubic acts trivially there, since it multiplies the prime by a cube root of unity. This quotient of stable subgroups of $V$ must vanish, by semisimplicity of the order-three action and the absence of fixed vectors. Conjugation here is by a lift in inertia, so its action is exactly the original tame action on $V$. This use of an unramified extension does not require descent of any root number.

The first quadratic step now has jump one, since it is below $3y\le9/2$ and three is excluded. The second jump is odd and below $6y-1$. It cannot be five, because $f_1(3)=5$ and the second action too factors through the projective image. Explicitly the ramification image for the quadratic intermediate is the intersection with its stabilizer at the corresponding upper index, so a jump at five would require a jump at three before that first quadratic. The remaining possibilities are one or three, and also seven if $y=3/2$. One and three precede the transformed octic level $f_1(21/8)=17/4$, giving §§1–3. At seven the final pair is $(17/4,9)$ and strict twisting applies.

This exhausts all tests. In particular the apparently difficult order of quadratic jumps one then five, or three then one, is handled by the tame fixed subspace reduction before making the tame base change. The proof of (1) is independent of the labeling of the octic rows at level one.
