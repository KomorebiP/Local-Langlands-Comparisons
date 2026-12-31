# Rank eight and Swan seven over a binary residue field

30 December 2026 · Arithmetic construction for review

I work over $F=\mathbf F_2((t))$ with constant-coefficient sign and trace pullbacks. The representations constructed below, their duals, and all products of them with tests of level below one can be transported by [Dyadic §4](Dyadic.md). The equations of auxiliary extensions and the individual higher line sums in this note use equal characteristic. Write $\zeta=\exp(2\pi\mathrm i/8)$, $W$ for the standard root of a centered rank-eight entry, $I=W^8$. An orbit means a family up to unramified twist.

## 1. The inventory

I obtain the following 64 orbits. For the octic fields put $u^8=t(1+h u^4+u^g)$, and induce $\lambda$ of break $7-g$ with
$$
 \lambda(u)=1,\quad \lambda(1+u)=\zeta^j,\quad
 \lambda(1+u^3)=\mathrm i^l,\quad \lambda(1+u^5)=(-1)^r.
$$
The quartic field is $L=F(u)$, $u^4=t(1+u)$, and its inducing entries $V$ have rank two and Swan five. Here and below use independent prime variables on different fields.

| Construction | Labels | Count | $I$ |
|---|---|---:|---|
| Octic $g=1,h=0$ | $0\le j<8$, $l=1,3$, $r=0,1$ | 32 | $\zeta^{-j}$ |
| Octic $g=3,h=0$ | $j=1,3,5,7$, $l=0,2$, $r=0$ | 8 | $(-1)^{l/2}$ |
| Octic $g=5$ | $h=0,1$, $j=2,6$, $l=r=0$ | 4 | $1$ |
| Quartic, $V$ induced from a quadratic | $d,b=0,1$, $j=1,3$ of §3 | 8 | $\mathrm i^j(-1)^{b+d}$ |
| Quartic, $V$ primitive | $e=0,1$, $0\le k<4$ of §3 | 8 | $(-1)^k$ |
| Primitive of rank eight | $e,f=0,1$ of §4 | 4 | $1$ |

In each case the ground break is purely $7/8$. Thus every nonzero irreducible constituent has rank divisible by eight by Swan integrality, giving irreducibility. The restriction to inertia is irreducible by coprimality. The same holds on wild inertia since the orbit on wild constituents has odd length dividing eight and the stabilizer modulo wild inertia is cyclic in a finite inertia image. The same argument applies in rank two at slope $5/2$. Each ground family has eight centered lifts, with distinct roots since the shift exponent seven is coprime to eight. The arithmetic count recalled in [Geometry-route §1](Geometry-route.md) gives $2^6=64$, so distinctness suffices for exhaustion. There can be no induction through a quadratic extension of $F$. An unramified quadratic induction is reducible on inertia, and a ramified quadratic permutation has positive break at least one while a block permutation is trivial on any group acting trivially on the original representation.

## 2. The octic fields

All four equations give a single lower permutation jump $g$ after inclusion of the tame part of order seven. More precisely a nonzero difference $Z$ of roots has $u$-valuation $1+g/7$. For $g=1,3$ this is [S5-arith §2](S5-arith.md). At $g=5$ the equation is
$$
 Z^7=t\big(Z^4+(u+h)Z^3+u^4\big).
$$
Both intermediate terms lie strictly above the Newton edge even for $h=1$. Over enlarged unramified constants one seventh root $\rho^7=u$ splits the differences by simple-root lifting. The denominator forces degree seven. The regular wild group of order eight has nonidentity elements changing $\rho$ by relative order $g$, so the sole positive upper jump is $g/7$. It is elementary abelian by the single jump. All permutations lie in the affine group on three binary coordinates, hence have sign one. The index $7/8$ becomes $8(7/8)-g=7-g$, giving the stated ground break.

On the closure over enlarged constants the line has break $m=7(7-g)$. A nonidentity wild translation changes $\rho$ by a factor $1+c\rho^g+\cdots$, $c\ne0$. Its conjugate line differs at precisely $m-g$. Indeed the odd power $m-g$ detects the last digit on $1+a\rho^{m-g}$ by varying $a$ and trace duality. Higher digits are unchanged. Consequently the ground last projective break is
$$
 \frac{g+(m-2g)/8}{7}=\frac{49-g}{56}>\frac57 .
$$
The eight eigenspaces there are distinct and recover the inducing lines and their stabilizers. Different lines in a fixed field cannot be identified by a field automorphism since the nontrivial differences have nonintegral valuation. The two $g=5$ fields are distinct. In any such field the ratio of two primes is one modulo the prime, so their eighth powers have the same first seven relative digits. The fourth digit of $u^8/t$ is therefore an invariant.

For the standard value the additive differential on the inducing field is $u^{g-1}\,\mathrm du/(1+h u^4+u^g)$, giving Tate argument $u^{-7}$. The line has even break $n=7-g$. Averaging on the units of depth $n/2+1$ leaves two summands of modulus one divided by $\sqrt2$. Each summand is an eighth root, and the normalized sum has modulus one, so the two summands have ratio $\pm\mathrm i$. Thus the raw eighth power is one including the induction constant. The determinant at $t$ is $\lambda(1+h u^4+u^g)^{-1}$. The centering correction to the eighth power is its inverse seventh power, giving the first three entries.

## 3. The quartic field

The permutation jump of $L/F$ is $1/3$ and its index change above the jump is $x\mapsto4x-1$, as in [S3-fields §2](S3-fields.md). In particular $7/8$ gives $5/2$. Normalize $\delta=\det V$ by $\delta(u)=1$. The determinant of $X^0=\operatorname{Ind}_{L/F}V$ at $t$ is $\delta(1+u)^{-1}$ and
$$
 I=W_L(V)^8\,\delta(1+u)^7 .                                    \tag{1}
$$

### 3.1. Eight quadratic inductions

For $d=0,1$ use $B=L(s)$ with
$$
 s^{-2}+s^{-1}=u^{-1}+d,\qquad u=\frac{s^2}{1+s+d s^2}.
$$
Take $V=\operatorname{Ind}_{B/L}\mu$, with
$$
 \mu(1+s)=\zeta^j,\quad \mu(1+s^3)=(-1)^b,\quad
 \mu(s)^2=(-1)^d\mu(1+s+d s^2).
$$
Here $j$ is odd modulo eight and $b$ binary. The line has break four and is trivial at depth five. The last prescription gives the determinant normalization by the permutation sign $\operatorname{AS}(u^{-1}+d)$. The quadratic jump one gives the desired $5/2$. Conjugation sends $s$ to $s/(1+s)$, hence $j$ to $-j$ and $b$ to $b+1$. This leaves exactly the representatives $j=1,3$ for each $b$. There is no overlap between $d=0$ and $d=1$. The projective inertia acts by a cyclic diagonal subgroup of order four, since the eigenvalue ratio on $1+s$ is $\zeta^{2j}$ up to inversion and all unit ratios have order dividing four. The other coset exchanges the two lines and has projective order two. The cyclic subgroup of order four is intrinsic and so is its pair of eigenlines. The Weil action on that pair recovers the inducing quadratic field.

The permutation sign is negative at $1+u$, and $1+u$ has first nonzero digits $s^2+s^3+(1+d)s^4$ after subtracting one. Hence $\delta(1+u)=\mathrm i^j(-1)^{b+d}$. The differential on $B$ is $s^2\,\mathrm ds/(1+s^3)$, so the Tate argument is $s^{-7}$. The unit sum has eighth power one as in §2. Since $\mu(s)^2$ is a primitive eighth root, $\mu(s)^{56}=-1$. This gives $W_L(V)^8=-1$ and proves the table by (1).

### 3.2. Eight primitive entries of rank two

Put $v^3=u$, use $e=0,1$, and take the quaternion tower
$$
 x^4+x=v^{-5}+e v^{-2},\qquad Z^2+Z=x^3 .
$$
The symplectic lifts $D_{5,e}$ are constructed as in [Quaternion §1](inputs/Quaternion.md). The translations, their lifts on $Z$, Frobenius, and the order-three rotation have the same relations, with the rotation using $x\mapsto\omega^{-5}x$ when $v\mapsto\omega v$. The projective characters have reduced poles $\alpha v^{-5}+e\sqrt\alpha\,v^{-1}$ for $\alpha\in\mathbf F_4$, giving distinct projective kernels. To check the central sign, use $Y^4+Y=v^{-5}$ and $T^4+T=v^{-1}$. With $x=Y+eT^2$ we have, modulo Artin–Schreier differences,
$$
 x^3\sim Y^3+e(T^3+Y/v).
$$
In the $Y$ field put $Y=\pi^{-5}$, so $v^{-1}=\pi^{-4}(1+\pi^{15})^{1/5}$. The poles fifteen and nine give upper indices $5+(15-5)/4=15/2$ and $5+(9-5)/4=6$ over the $v$ field. The $T^3$ term ends at $3/2$. The largest break above both projective groups is therefore $15/2$, giving $5/2$ over $L$.

Use $V=D_{5,e}\beta^k$ for $0\le k<4$, where $\beta(u)=1$, $\beta(1+u)=\mathrm i$ and $\beta$ has break two. None of these twists lowers the break. A self-twist would occur in the endomorphism representation. On wild inertia the three nonidentity projective sign characters there are permuted transitively by the tame cubic rotation. Thus no nontrivial character of $L$ on wild inertia gives a self-twist. The same argument excludes quadratic induction by a ramified quadratic field, and an unramified quadratic induction would contradict inertia irreducibility.

Here $\delta=\beta^{2k}$. The dual is $V\delta$, with $\delta$ of break at most one. Strict twisting and duality therefore give $W_L(V)^2=\pm1$. Formula (1) yields $(-1)^k$.

### 3.3. Distinction on induction to rank eight

Each $V$ above has last projective break at most two over $L$. In §3.1 the line ratio has break three upstairs, by conjugation on $1+s^3$ and agreement on depth four, giving $(3+1)/2=2$. In §3.2 the projective break is $5/3$. Thus above $3/4$ on the ground field each of the four blocks of dimension two is scalar, excluding coincidence with any octic row of §2.

Let $G$ be ground inertia, $H$ the inertia of $L$ and $J$ the inertia of its normal closure, so $G/J=A_4$ and $H/J$ is a point stabilizer. The four translates on $J$ are each irreducible by wild irreducibility of $V$. They are distinct. Otherwise primitivity of the four-letter action forces all four equivalent. The multiplicity space would then be an irreducible projective representation of $A_4$ of dimension four by Clifford theory, impossible since $4^2>12$ by the twisted group algebra bound. Thus the four isotypic summands are intrinsic. Precisely one is fixed by $H$, and its action recovers $V$ on inertia. This proves distinction of all sixteen quartic families.

## 4. Four primitive towers of rank eight

For $e,f=0,1$ use
$$
 v^9=t,\qquad y^{64}+y=v^{-7}+e v^{-16}+f v^{-160},\qquad
 Z^2+Z=y^9+e/t+f/t^3 .
$$
Over enlarged constants the projective translations are $\mathbf F_{64}$ with reduced Artin–Schreier classes
$$
 \alpha v^{-7}+e\alpha^4 v^{-1}+f\alpha^2 v^{-5},
 \qquad \alpha\in\mathbf F_{64}.
$$
These four spaces are distinct by the leading coefficient. The rotation by a ninth root $\lambda$ sends $y$ to $\lambda^{-7}y$ and fixes $Z$. The central sign is checked as follows.

Let $Y,T,U$ solve the three additive equations $X^{64}+X=v^{-a}$ for $a=7,1,5$ respectively. Write $y=Y+e T^{16}+f U^{32}$. Then
$$
 y^9+e/t+f/t^3\sim
 Y^9+e(T^9+Y^{32}/v)+f(U^9+Y^{16}/v^5)+ef\,T^4/v^5.              \tag{2}
$$
Indeed the $Y$ cross terms reduce to $Y/v^2$ and $Y/v^{20}$. Adding the two correction terms replaces $Y$ by $Y^{64}$ in each, giving the indicated powers on reduction. The remaining cross term reduces to $T^4 U+T U^{16}\sim T^4(U+U^{64})$.

In the $Y$ field take $Y=\pi^{-7}$, $v^{-1}=\pi^{-64}(1+\pi^{441})^{1/7}$. The pole of $Y^9$ is 63. The two mixed terms there have initial pole orders 288 and 432, reducing to 9 and 27 with no other polar terms. The last term of (2) in the $T$ field has pole at most 324 before reduction, giving upper index at most $1+(324-1)/64$ over the $v$ field. The $T^9,U^9$ terms end at $9/8,45/8$. Thus the largest index is $7+(63-7)/64=63/8$ from $Y^9$, above all projective groups. Its nontriviality holds on the common upper group since this group already fixes all three projective fields.

Apply the Heisenberg construction of [Wild-route §5](Wild-route.md) as in [S5-arith §2](S5-arith.md). Translation differences and the central relation are unchanged. The irreducible symplectic lift has break $(63/8)/9=7/8$, giving $I=1$ by duality. The projective tame action is irreducible of order nine on six binary dimensions. In a nontrivial system of imprimitivity wild inertia must act transitively. Its scalar center acts trivially on the blocks, so the elementary abelian translation space would have a proper nonzero quotient stable under tame action. Indeed a transitive abelian permutation image is regular and the block count is at most eight. This proves primitivity, completing the exhaustion.

## 5. The first test values

Write
$$
 R_X(Y)=\frac{W_F(X\otimes Y)}{W_F(X)^m\det Y(t^7)}
$$
for a rank-$m$ irreducible test $Y$ of level $y<7/8$. Both sides of this ratio change equally under unramified shifts of either entry. Normalize $\det Y=1$ since its restriction to units is tame and the residue field is binary. The unequal-level pair Swan is $7m$. For all rows $R_X(Y)=1$ if $y<7/16$ by [Deligne–Henniart 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22). For the quartic inductions this extends to $y\le1/2$ by the index change on $L$, giving at most one, strictly below half of $5/2$. Use induction in dimension zero.

For the primitive rank-eight towers the answer is one for **every** lower test of rank at most four. Restrict to $v^9=t$. As in [S5-Hc §1](S5-Hc.md) the isotropic translation space $\mathbf F_8$ gives a line on an octic with single permutation jump seven. The same cyclic equations work with $X=y^8+y+d$, $d^2+d=1$, and the two displayed central corrections in the second cyclic equation. The line has break $7+8(63/8-7)=14$. Every lower test in these ranks has $y\le3/4$, so on the octic its largest break is at most $27/4<7$. Strict twisting with determinant one and induction gives one. The tame restriction raises the original ratio to its ninth power by strict comparison with the permutation representation, using the equal dimensions and breaks. The ratio has two-power order by [Deligne–Henniart 4.2](https://publications.ias.edu/sites/default/files/Number43.pdf#page=20) applied to $Y-m$ against $X$. This proves descent.

## 6. The remaining lower tests on the quartic inductions

For either sign of the cubic $B(\pm\mathrm i)$ of [S5-arith §1](S5-arith.md), and the quartets of [S6-wild §1](S6-wild.md), I obtain

| Inducing $V$ | Cubic | $C_\pm$ | $R_0,R_1$ |
|---|---:|---:|---:|
| §3.1 | $-1$ | $1$ | $-1$ |
| §3.2 | $-1$ | $-1$ | $1$ |

The entries are $R_X(Y)$. Use induction in dimension zero to replace the rank-eight entry by $V$ and restrict the test to $L$. In the proof a subscript on a line also denotes norm pullback. The finite calculations of §§6–7 are in [S7_wild.py](S7_wild.py). It uses binary series and the multiplication determinant and Tate routines of [S6r_octic.py](S6r_octic.py). I give the fields, precision and formulas below.

### 6.1. A common line over a quadratic

Put $M=L(v)$ with $v^3=u$. The restriction $V_M$ is induced from a line $\alpha$ on a quadratic $J/M$ with prime $z$. Here are the two constructions.

* In §3.1 take $z^3=s$ and $v=z^2(1+z^3+d z^6)^{-1/3}$. The jump is three, and $\alpha=\mu_J$ has break twelve.
* In §3.2 put $X=x^2+x+\omega$ with $\omega^2+\omega=1$, and take $J=M(X)$. Thus $X^2+X=v^{-5}+e v^{-2}+1$. The jump is five. The prime $z=v^3(X+e/v)$ gives $z^2+z v^3=v+e v^5+v^6$. Use $\alpha=\lambda\beta_J^k$, with $\lambda$ a faithful line of the cyclic quartic $Y^2+Y=X$, $S^2+S=XY$, adjusted by an unramified character. Indeed $Y=x+c$, $c^2+c=\omega$, gives $x^3\sim XY$ over enlarged constants. The linear coefficient left modulo Artin–Schreier differences is $1+\sqrt c+c^2=0$. This realizes the central sign. The two inverse lines give the quaternion representation on inertia, and an unramified shift gives the required lift. The line $\lambda$ has break $5+2(15/2-5)=10$, whereas $\beta_J$ has break seven.

Here and in §7 I use the cyclic line computation of [S5-Hc §2](S5-Hc.md). For $S^2+S=XY+T_0$ choose the negative-power polynomial $g$ removing the even polar terms from $X$ modulo Artin–Schreier differences. Put
$$
 A=X+g^2+g,\qquad T=T_0+Xg+g^2 A .
$$
Replacing $Y$ by $Y+g$ gives the right side $A(Y+g)+T$ up to Artin–Schreier differences. Reduce the poles of $T$ as well. For a line of break $2m$ and $A$ of pole order $m$, prescribe the square by $\operatorname{AS}(A)$. On each odd generator $1+z^i$ below depth $2m+1$ try both square roots. Keep the choices giving the prescribed signs on the units $1+y+y^2 A$ for $y=z^i$, $(m+1)/2\le i\le 2m$. Their sign exponents are the residues of
$$
 \frac{(A+T)\,\mathrm dy+T y^2\,\mathrm dA+A^2y\,\mathrm dy+A y\,\mathrm dA}{1+y+y^2 A}.
$$
Only the constant and polar parts of $A,T$ are needed in these checks. Indeed $2i>m$ and the denominator is a unit. In both applications the positive terms of $A$ start above degree $m$, checked directly in the script, so they do not contribute even to the products. The two inverse choices give the same final tests.

### 6.2. Cubic and monomial tests

The following notation uses the principal character $\beta$ of §3.2. For a line $\xi$ on $M$ put
$$
 B(\xi)=W_J(\alpha\xi_J)/W_J(\alpha).
$$
The cubic answer is $B(\operatorname{AS}(v^{-5}))$. In fact [S5-arith §4.1](S5-arith.md) gives the restricted inducing line $\operatorname{AS}(v^{-5})$ times the unramified sign. That sign acts at exponent 21 on the rank-two product over $M$. It cancels the determinant correction $-1$ in $W_M(V_M)/W_L(V)^3$, since the cubic permutation sign is unramified quadratic and $V$ has shift exponent seven.

For the quartic $C_p$ with $p=\pm\mathrm i$ let $\beta_p(1+u)=p$, $\beta_p(u)=1$ and $\beta_p^2=\chi$. I obtain
$$
 R_X(C_p)=
 B((\beta_p)_M)^{1/3}
 B\big((\beta_p)_M\operatorname{AS}(v^{-5}+v^{-1})\big).             \tag{3}
$$
Take the cube root in the group of two-power roots. Indeed the marked summand gives $W_L(V\beta_p)/W_L(V)$, whose cube is $B((\beta_p)_M)$ by tame restriction. The ratio has two-power order by applying DH 4.2 with $4(\beta_p-1)$ against $V$. On the off-diagonal cubic field put $w^3=t$, $q=w/u$, so $q^3=u/(1+u)$. The other line is the conjugate of $(\beta_p)_M$ under $q\mapsto q/(1+q)$. Its quotient by $(\beta_p)_M$ on units is $\operatorname{AS}(q^{-5})$, as in [S6r-quadratics §2](S6r-quadratics.md). This agrees on units with $\operatorname{AS}(v^{-5}+v^{-1})$. At $v$ the quotient is $p$ since $v$ changes by $(1+q)^{1/3}$ and $N_{M/L}(1+q)=(1+u)^{-1}$. The unramified factor contributes $p^{21}=p$. Together with the cubic permutation correction $-1$ and the normalization $p^{-7}=p$ for the raw quartic, its product is one. This proves (3).

In the two fields $J$ the differential $\mathrm du/(1+u)$ has orders eight and ten respectively. Use Tate argument $z^{-21}$ in each numerator and denominator. The exterior change is $\xi(N_{J/M} z)^{21}$. Norms of $z$ and the successive unit generators to $M$ through $v^7$ suffice for all the $\xi$. All sums in §6.2 are checked also by full enumeration in the Tate routine.

### 6.3. The two towers

Pass first to $M$ and then to $M'=M(t^{1/5})$. Put $J'=JM'$. The desired ratio is raised to the fifteenth power by tame restriction, using the same cancellation on numerator and denominator as in §5. It has two-power order by DH 4.2. The line $\alpha_{J'}$ has break 60 or 50 respectively.

Use [S6q-mixed §§2–3](S6q-mixed.md) with its leading labels one. Write $N$ for the tower field of prime $\pi$ over $F(t^{1/5})$, $\lambda_i$ for its line of break six inducing the tower $R_i$, and $K=NL$ with prime $\rho$. As in that calculation $K/L(t^{1/5})$ is quartic of jump seven. Thus $K'=KM=K(\rho^{1/3})$ is quartic over $M'$ of jump 21. Write $Q=K'J'$. The quadratic jumps on $J'/M'$ are 15 and 25. The two permutation fields are linearly disjoint after adjoining unramified constants since the jumps differ. The subgroup rule gives

| Case | $Q/K'$ jump | $Q/J'$ jump | $\alpha_Q$ break | $(\lambda_i)_Q$ break | differential order on $Q$ |
|---|---:|---:|---:|---:|---:|
| §3.1 | 15 | 27 | 159 | 99 | 260 |
| §3.2 | 37 | 21 | 137 | 77 | 282 |

Here the pullback of $\lambda_i$ first has break $5/3+4(6-5/3)=19$ on $K$ and 57 on $K'$. The differential order on $K$ is 40, on $K'$ it is 122. On $Q$ use $c=z^{-21}$ in both sums since $v_Q(z)=20$.

Write $E_Q(\sigma)$ for the normalized Tate unit sum at $c$, omitting $\sigma(c)^{-1}$. Then
$$
 R_X(R_i)^{15}=\frac{E_Q(\alpha_Q(\lambda_i)_Q)}{E_Q(\alpha_Q)}.    \tag{4}
$$
Indeed project first to $J'$, where $R_i$ is induced from $Q$. The permutation of $Q/J'$ has jump strictly below half the break of $\alpha_{J'}$. Its determinant is unramified since inertia acts by translations of four letters. The permutation correction to the denominator is its inverse evaluation on $c$ by strict twisting. It cancels the exterior line change because $R_i$ has determinant one. More explicitly the argument $z^{-21}$ on $J'$ has valuation $-105$ and the linearizer of $\alpha_{J'}$ has that same valuation, which suffices for the unramified sign.

For the finite check the functions implementing the two fields keep 140 digits of $\pi,u$ in $\rho$ by the fixed point equations of S6q-mixed. Put $a^3=\rho$ and $v^3=u$. Use $Y^2+Y=F$ with $F=v^{-3}+d$ in the first case and $F=v^{-5}+e v^{-1}+1$ in the second. Remove the negative even powers of $a$ by adding $g^2+g$, leaving $D$ of pole order $j=15,37$. Put $r=(j+1)/2$, $x=a^r(Y+g)$. The relation
$$
 a=(x^2+a^r x)/(a^j D)
$$
contracts in $a$ since the denominator is a unit series. Recover $z$ from $z^{-3}=Y$ in the first case and $z=v^3 Y$ in the second. The script checks these fields by substitution. Use the differential $\mathrm du/(1+u)$, stripping its leading power and multiplying by $(z/x^{20})^{-21}$ for the chosen argument. Use the binary tower digits of [S6r-octic](S6r-octic.md) in both orientations. Norms by multiplication determinants from $Q$ to $J$ and $N$ need at most $20\cdot14=280$ and $24\cdot8=192$ digits respectively including the prime norms. The series for $x$-coordinates are kept modulo $x^{440}$, enough also for the differential through degree 419. In solving for $a$ the unit $a^j D$ is known through at least degree 236 in $a$, and $v_Q(a)=2$. These precisions give all the terms of (4).

## 7. Seven unramified line probes of level one

For $k=\mathbf F_{2^l}$, $1\le l\le4$, take $d_0\in k^\times$ of exact degree $l$ up to Frobenius. Write $F_l$ for the unramified extension. Use the line $\xi$ on $F_l$ trivial at $t$ and on residue lifts, with value $(-1)^{\operatorname{Tr}(d_0 x)}$ on $1+t[x]$ and trivial at depth two. In characteristic two this is $\operatorname{AS}(d_0/t)$. Put
$$
 U(d_0)=\frac{W_{F_l}(X_{F_l}\xi)}{W_{F_l}(\xi)^8},
 \qquad f_{d_0}(T)=\prod_{j=0}^{l-1}(1+T/d_0^{2^j}).
$$
Here $X$ is centered. By induction in dimension zero this is the ground ratio against $\operatorname{Ind}_{F_l/F}\xi$, and $W_{F_l}(\xi)^8=1$ by duality. In the notation of [S7-matrix](S7-matrix.md) and [S7_lines.py](S7_lines.py), the following labels give the seven values $H(f_{d_0})=U(d_0)$, as well as the earlier standard and lower answers. All exponents are modulo eight.

| Family | $(a,b,c)$ | $(u_{\rm label},v_{\rm label})$ |
|---|---|---|
| §3.1, $(d,j,b_0)$ with $b_0$ the sign bit there | $(0,1,1)$ | $(4-j+2jb_0+4d,\,4d)$ |
| §3.2, $(e,k)$ with $k$ the twist exponent there | $(0,1,0)$ | $(2k+4e(1-k),\,4(e+k))$ |
| §4, $(e,f)$ | $(0,0,0)$ | $(4e,\,4f)$ |

For clarity $H$ is the character of the principal units modulo $T^8$ taking the generators $1+T^j$ for $j=1,3,5,7$ to $\zeta$ raised to the respective exponents
$$
 -u_{\rm label}+4(a+b+c+1),\quad -v_{\rm label}+4a,\quad 4b,\quad 4 .
$$
These particular probes distinguish all twenty rows. I prove the mixed-characteristic assertion separately in §8.

### 7.1. Quartic inductions

Extend all the fields of §6.1 unramified to $k$. Use the raw $V$ there. The correction to $U$ for centering $X^0$ is $\delta(1+u)^l$, because the standard shift exponent after twisting by $\xi$ is eight on $F_l$. Induce first to the quartic, with induction constant squared, then restrict to the tame cubic. This cubes the uncentered root since the permutation determinant is unramified and its exponent at the rank-two entry of break three on $L$ is eight. On the quadratic $J$ the two breaks of $\xi_J$ are 15 and 13 by the index change from nine on $M$. The additive differential has order eight or ten. In both cases the Tate argument is $z^{-24}$.

The quadratic induction constant and exterior factor have product one. In §3.1 the constant before unramified extension is $W_M(\operatorname{AS}(v^{-3}+d))=-1$ by the sum at $v^{-6}$ with differential $v^2\,\mathrm dv/(1+v^3)$. The exterior value $\mu(s)^{24}=-1$ cancels it. In §3.2 the constant is $W_M(\operatorname{AS}(v^{-5}+e/v+1))=1$. Indeed at $v^{-8}$ the surviving unit is one modulo $v^3$ and the additive value is one. The line $\lambda$ has $\lambda|_{M^\times}$ equal to the quadratic permutation sign by the determinant. Its unit values have order dividing four, so $\lambda(z)^8=1$ by expressing $v$ as $z^2$ times a unit. The additional $\beta$ values have fourth power one. The two permutation signs have even shift exponents six and eight respectively, so their roots go to their $l$th powers under unramified restriction. The exterior values do the same by norm.

Thus the raw cube is just the normalized Tate unit contribution for $\alpha\xi_J$. It is an eighth root by the single surviving class and the orders of the unit values. The raw root itself has two-power order by DH 4.2 applied to $X^0-8$ against $\xi$ after raising to a power killing the determinant. This also applies after unramified extension. Raise the computed cube to the third power and restore the centering correction.

### 7.2. Primitive towers

For this paragraph use the $v$ of §4, $v^9=t$, and write $U_0=F(v)$. Let $N=U_0(X)$ with
$$
 X^8+X=v^{-7}+e v^{-16}+f v^{-160}+1 .
$$
As in §5 take the cyclic line of break fourteen on $N$ with $T_0=e v^{-9}+f v^{-27}$ in the prescription of §6.1. The induction to $U_0$ is the symplectic lift restricted from $F$, up to a shift absorbed in the line. The determinant of the permutation is one, so the line is trivial on $U_0^\times$.

Here is a prime $\pi$ and an explicit expansion including the larger pole $160$. Put $h=\pi^8/v$,
$$
 E=1+f\pi^{36}+e\pi^{40},\qquad B=(\sqrt E)^5,\qquad
 X=\pi^{-7}+f\pi^{-20}B+e v^{-2}+f v^{-20}.
$$
The equation to solve is
$$
 h^7=1+\pi^{49}+\pi^{56}+e\pi^{40}h^2+
 f\big(\pi^{36}B+\pi^{-104}(E^{20}+h^{20})\big).
$$
The right side followed by seventh-root extraction preserves $h\equiv E\bmod\pi^{49}$ and contracts there. A change of order $j\ge49$ in the last term has order at least $4j-104>j$. This realizes the field since its degree over $U_0$ is eight by the translation equation. The script keeps 480 digits of $h$ and reduces the cyclic equations by the rule of §6.1, keeping $X$ through all powers below 160 before the products. This suffices since $g$ has pole order at most 80 and the largest negative order encountered in $g^2 A$ before cancellation is at most 320.

The root of the symplectic entry times $\xi$ is a sign. Tame ninth restriction preserves it by the even shift exponent eight. The octic induction constant is one by the determinant-one orthogonal formula of [Deligne (1.4)–(1.5)](https://publications.ias.edu/sites/default/files/Number26.pdf#page=3). The pullback of $\xi$ has break $7+8(9-7)=23$. Use Tate argument $\pi^{-72}$ since $\mathrm dt/t=\mathrm dh/h$ has order 48. The exterior factor is trivial since the cyclic line takes $\pi^8=vh$ to one by $h\equiv1\bmod\pi^{36}$. Again there is a single surviving unit.

### 7.3. Calculation of the units

Here are the common operations of the function implementing the twist in [S7_wild.py](S7_wild.py). For prime $x=z,\pi$ and argument $x^{-n}$, $n=24,72$, put $G=x^n/t$ and write $\mathrm dt/t=x^D J_0\,\mathrm dx$. Work through depth $q-1=n-D-1$. Evaluate the line on a unit $C(x)$ by the unramified norm of $C$ into the original binary line, multiplied by
$$
 (-1)^{\operatorname{Tr}\big(d_0 [x^{n-1}]G C'/C\big)}.
$$
Use the truncated polynomial representative of the unit. The value is independent of continuation by the break of the character. Read the resulting line on $1+b x^j$, $q/2\le j<q$, as the trace sign of $b[x^{q-1-j}]R$ for a polynomial $R$ of degree below $q/2$. Divide this polynomial by $J_0$ modulo $x^{q/2}$. For that unit the inverse line value times the trace sign of its product with $J_0$ at degree $q-1$ is the whole normalized sum after removing the exterior. This follows by averaging on depth $q/2$. The script uses all seven irreducible polynomials of the indicated degrees and checks both orientations of each cyclic line. It compares the results to all 64 characters of the specified split form and checks uniqueness and the labels in the table.

## 8. Mixed characteristic for the level-one line probes

The level-one characters of §7 need a separate argument because the ground length-one comparison covers strictly smaller breaks. Here I use [Česnavičius–Imai §§2.3–2.11](https://arxiv.org/pdf/1504.02546#page=4) at several lengths. Add a prime to the field symbol to denote its mixed-characteristic counterpart. Use the same prime variable on both sides of each comparison. If a field prime is $x$ and the comparison length is $n\le v(2)$ on the mixed side, choose the triple isomorphism by the common truncated coefficients through $x^n=0$ and the prime lift $x\mapsto x$ on the maximal ideal module modulo $x^{n+1}$. In particular a positive-valuation coefficient of an Eisenstein polynomial lifts by the same digits through $x^n$. The isomorphism preserves inertia, filters, decomposition into subgroups, and epsilon factors for corresponding additive characters on entries of break strictly below $n$.

I use one consequence concerning characters on units. A line of break strictly below $n$ on the equal-characteristic field corresponds on units to the same character of the truncated units. Indeed choose corresponding additive characters, and compare the two root identities also after scaling by any pair of matching units. The additive characters still correspond. The scaling law gives equality on these units. The same observation applies to determinants. Prime values can be normalized separately by unramified twists.

### 8.1. Quartic inductions

Use the actual quartic $u^4=t(1+u)$ in both fields. On $L$ use comparison of length four for the rank-two inducing representations. This is allowed since $v_{L'}(2)\ge4$. The trace additive characters have conductor ideal exponent zero and correspond at length four, also after unramified extension. Indeed the traces of $u^{-m}$ for $1\le m\le4$ are integral with the same residues by the reciprocal polynomial $Z^4+Z^3-t^{-1}$. The possible $4/t$ term has positive valuation. This verifies the required additive comparison on the four negative digits.

The pullback of $\xi$ to the quartic has break three, and its units agree with the equal-characteristic line. This follows by computing $N(1+[a]u^j)$ modulo $t^2$ by the multiplication determinant. The constant term as a polynomial in $t$ is one, and the coefficient of $t$ reduces to the same residue in both fields, for every residue lift $[a]$. In particular the third digit is nontrivial and the higher ones are trivial. The prime values can differ by an unramified sign since $N(u)=-t$ in mixed characteristic. This does not affect the root of the rank-two product of shift exponent eight. The length-four comparison therefore applies directly to the twisted rank-two entry, and the permutation constant in induction to the ground field squares to one since its determinant is unramified. A possible unramified adjustment of the transferred $V$ can always be made to center the induced entry. Its determinant before adjustment has order dividing four since the original determinant does. Any correction restoring $\delta(u)=1$ has eighth power one and affects neither the level-one products nor the eighth power of the standard root. The corrections by $\delta(1+u)$ in (1) and §7.1 agree.

For consistency with the earlier lower table, length-one transfer on $F$ preserves the quartic induction system. The resulting field is the same quartic by [S5-unit §6](S5-unit.md), and its inducing representation still has break $5/2$. The two groups of eight in §3 are distinguished on projective inertia by the dihedral group with a cyclic subgroup of order four versus the quaternion model with projective wild four-group and an order-three inertia action. These group properties survive either transfer. Each transfer exhausts the sixteen families on $L'$ by the count and the inertia argument of §3.3. All the lower ratios are constant in each of the two groups. Thus the length-four choice works for those ratios as well, with the standard value already checked directly. No compatibility of individual spare digits under two unrelated choices of triples is needed.

### 8.2. Lifting the primitive tower and its inducing line together

Take the tame field $U_0$ and $N$ of §7.2. Write $A/N$ for the cyclic quartic defining its line before unramified adjustment. Over $U_0$ the normal closure of $A$ has largest break $63/8<9$. To see the inertia group, enlarge the constants. The field of $y,Z$ from §4 contains $A$, by the cyclic construction of S5-Hc §1 with the two correction terms. Its group is extraspecial of order 128. The subgroup fixing $A$ has order four and misses the center because the cyclic line sees the central sign. Its core is trivial since every nontrivial normal subgroup of this extraspecial group meets the center. Thus this is the full splitting field over enlarged constants.

Use length nine on $U_0$ and length 72 on $N$. I explain how to realize these comparisons on one tower. In mixed characteristic use
$$
 \pi^8=v\,\widetilde h(\pi),
$$
where $\widetilde h$ is the coefficientwise integral lift with coefficients zero and one of the series of §7.2. This defines $N'/U_0'$ of degree eight by Weierstrass preparation and the Eisenstein criterion. Take any prime of $A$ and its Eisenstein polynomial over $N$. Lift its positive-valuation coefficients as series in $\pi$ with coefficients zero and one. This gives $A'/N'$ by length 72, since the largest jump of the cyclic quartic is fourteen.

Both $N'$ and $A'$ so obtained are also the images of $N$ and $A$ by the length-nine equivalence over $U_0$. For the first assertion use the monic Weierstrass polynomial of $\pi$. For the second take the norm of the lifted quartic polynomial, of degree 32 over $U_0'$. The prime generates the full extension by total ramification. In both computations work formally over $\mathbf Z_2[[v]]$ with the free rank-eight algebra defined by $\pi^8-v\widetilde h(\pi)$, by Weierstrass division. The two monic polynomials reduce modulo $v$ to the corresponding pure powers even before reduction modulo two. For the norm polynomial this follows since modulo $v$ all nonleading coefficients of the quartic lie in the nilpotent ideal $(\pi)$ of $\mathbf Z_2[\pi]/\pi^8$. Thus every nonleading coefficient is divisible by $v$. Reduction modulo two computes exactly the equal-characteristic polynomials, and changing any digit of a nonleading coefficient by an even integer times a positive power of $v$ has no effect modulo $v^{10}$ in $U_0'$ since $v_{U_0'}(2)\ge9$. This proves both claims by the Eisenstein description in §2.5 of Česnavičius–Imai. The argument also applies after enlarging unramified constants.

The mixed splitting field over enlarged constants therefore has the same extraspecial wild group. It is stable under $v\mapsto[\lambda]v$, $\lambda^9=1$. Indeed apply the same length-nine comparison over constants containing the ninth roots to each rotated polynomial. The rotated lifts still agree coefficientwise in the maximal ideal module, and their splitting fields agree on the equal-characteristic side by §4. Equality of splitting fields is preserved by the equivalence, since they are normal closures. Frobenius stability follows from the binary equations. One can do this over a finite normal constant extension large enough for all the indicated equations and closures. The four wild splitting fields remain distinct over unramified constants by the four distinct projective kernels in §4 and the equivalence applied simultaneously.

The tame action of order nine on the six-dimensional projective translation space remains irreducible. Explicitly the lower quotient $G_7/G_8$ in the ground splitting extension is this space, with $G_8$ the central sign. Lower groups on the wild part are unchanged by the tame step. The fundamental tame character acts to power seven or its inverse on this quotient by the action on the first nonzero difference of a prime. This is primitive of order nine, with binary degree six. The unique irreducible wild representation with the central sign is symplectic by its unchanged group and square map. As in Wild-route §5 it extends to a symplectic ground representation. More explicitly, use a tame complement over inertia and a symplectic implementing operator of order nine, unique among the two sign choices. Adjust a Frobenius lift by wild conjugation to normalize the complement. Its symplectic intertwiner then obeys the tame conjugation relation by uniqueness of the odd-order choice. The four resulting representations are primitive by the same block argument as in §4. They exhaust the four mixed primitive orbits, since the original count and the distinction of block systems are preserved by length-one ground transfer.

The cyclic quartic $A'/N'$ supplies a faithful line by length 72 with exactly the same unit values in $\pi$ as its equal-characteristic counterpart. It gives the inducing line for the mixed lift on $U_0'$, up to an unramified twist. Indeed the center at the final jump of the wild group fixes $N'$ since the latter has permutation jump seven, and acts nontrivially on $A'$ since it is central and the splitting action is faithful. The induced representation on inertia therefore has that central sign, and has dimension eight, so it is the unique irreducible one. On absorbing the unramified twist, the line is trivial on $(U_0')^\times$ by determinant transfer since the permutation sign is one. In particular its value on $\pi^8$ is one by $\widetilde h\equiv1\bmod\pi^{36}$. This also holds after unramified restriction. The induction constant from $N'$ is one by length-nine transfer of the permutation representation. The additive characters on $U_0,U_0'$ correspond at that length since the traces of $v^{-j}$, $1\le j\le8$, vanish and the trace on the residue field has multiplier nine. This proof does not use a general mixed-characteristic orthogonal sign assertion.

### 8.3. The boundary character on the lifted tower

Over the original binary field the lifted prime satisfies $\pi^{72}=t\,\widetilde h(\pi)^9$. Over unramified extensions the same equation applies. The norm of $1+[a]\pi^j$ modulo $t^2$ has constant term one and the same first coefficient in either characteristic by the multiplication determinant, as in §8.1. For the reduction one uses the monic Weierstrass polynomial over the formal ring in $t$, reducing to the pure power modulo $t$. This proves equality of all unit values of the pullback of $\xi$. The pullback has break 23 in both cases. Its prime value disappears at the even exponent 72.

For the additive sign at $\pi^{-72}$ the required traces are those of $\pi^{-j}$, $1\le j\le72$. The coefficients of the reciprocal monic equation except the constant are integral with matching residues by the same Weierstrass polynomial modulo $t^2$ after division by its constant coefficient. The constant has valuation $-1$ but its Newton contribution at the last step is multiplied by 72, hence has positive valuation. All required traces are therefore integral with matching residues. This proves equality of the unit Tate sums of §7.2. Restricting to the tame ninth-root field preserves the original sign also in mixed characteristic, by the unramified permutation determinant at even exponent eight and the eighth power of its induction constant. This proves the seven probe identities of §7 in either characteristic.
