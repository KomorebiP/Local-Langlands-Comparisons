# Reading a split simple type from tests of level one

30 December 2026 · Proposed general statement and proof for review

I use the split local integral calculations in [Ueda R, §§7 and 18.7](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=39). I work first with an arbitrary nonarchimedean local field $F$, residue field $k$ of cardinality $q$, prime $t$, and additive character $\psi$ of conductor ideal $\mathfrak p_F$, inducing $\psi_k$ on $k$. Take the ordinary pair, with the dual of the test in the integral. Write $W$ for the root at the central point. For a unitary unramified twist sending $t$ to $z$, its effect on a standard root of positive level is $z^{\mathrm{Sw}}$. Unit calculations suffice by unramified variation.

## 1. Result on the split side

Fix $n\ge2$ and a central character $\omega$ trivial on $1+\mathfrak p_F$, with $\omega(t)=1$. The inertial classes of supercuspidals of $\mathrm{GL}_n(F)$ of Swan $n-1$ with this central restriction on units are parametrized by **all** characters $H$ of
$$
 G_n=1+T k[T]\pmod {T^n}
$$
nontrivial on $1+T^{n-1}k$. For a centered representative $\Pi$ and a supercuspidal test $Y$ of rank $m$ and level $y\ge1$, let $D$ be the dual test parameter in the powers frame, with repetitions, $P_D$ its monic polynomial of degree $m$, and $d_0=P_D(0)$. I obtain
$$
 \omega(d_0)\frac{W(\Pi\times Y)}{W(Y)^n}=
 \begin{cases}
 H(f_D), & y=1,\\
 1, & y>1 ,
 \end{cases}
 \qquad f_D(T)=\overline{P_D(T/t)/d_0}\quad(y=1).                \tag{1}
$$
Here $f_D$ is evaluated modulo $T^n$. The values at level one for tests of ranks at most $\lfloor n/2\rfloor$ determine the character and give a reconstruction procedure. Each centered lift is then determined by the standard root. This is a statement about the split side alone. In particular it does not assume the existence of a matching arithmetic parameter.

## 2. Minimal types

Write $b=\lfloor n/2\rfloor$, $l=n-b$. Use the following Eisenstein polynomials, with arbitrary fixed integral lifts of the coefficients,
$$
 x^n=t\left(\sum_{i=0}^{b-1} a_i x^i+x^{n-1}\right),\qquad
 a_0\in k^\times,\quad a_i\in k\quad(i>0),\qquad B=x/t .
$$
The last monomial makes the polynomial separable also when the residue characteristic divides $n$. It can be omitted when using the possibly inseparable models of [S7-matrix](S7-matrix.md). It affects only the subleading coefficient in the calculation below. The field $K=F(x)$ is totally ramified, and $B$ is minimal of index $n-1$ on its complete ideal chain by coprimality. Use the radical $\mathfrak P$ of its chain order. By [R, Local input 16.1 and the field operators, pp. 87–88](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=87), the simple character on
$$
 H^1=U_K^1(1+\mathfrak P^l)
$$
is the trace character $\psi(\mathrm{tr}(B Z))$ on $1+Z$ in the second factor and an arbitrary compatible extension $\theta$ on $U_K^1$. Indeed the field units preserve the trace character, and the common restriction is on $U_K^l$. This is the minimal case of the simple character definition. The trace character is trivial on $U_K^n$. Thus there are $q^{l-1}$ choices, and $\theta$ factors through the copy of $G_n$ given by $T\mapsto x$ in $O_K/tO_K$. Even if $J^1$ is larger than $H^1$, the action of $H^1$ on the inducing space is scalar. The finite factor of multiplicity one permits every prescribed tame central character since $k_K=k$. Extend on a field prime, then center by an unramified twist. This produces supercuspidals of Swan $n-1$.

## 3. The integral

Put $s=(n-1)/n$. Let $P_B(Z)=Z^n+\sum_{j=1}^n c_j Z^{n-j}$. For a test as in §1 write $P_D(Z)=\sum_{i=0}^m d_iZ^i$. Then
$$
 v(c_j)\ge1-j,\qquad v(d_i/d_0)\ge\lceil iy\rceil.
$$
I compare two applications of the integral, replacing the first representation by a depth-zero reference of trivial center for the second application. For example a regular residue character of order $(q^n-1)/(q-1)$ is trivial on $k^\times$ and has full orbit since its order exceeds $q^{n-1}-1$. Center its depth-zero lift. Its answer is $W(Y)^n$ by the scalar replacement in [R 18.18–19](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=125). This uses the evaluations in the proof of R, as in [Separated §§2–4](Separated.md). The same-class assertion of 18.18(iii) alone would be insufficient.

For clarity, in the meeting powers frames of weights $-iy$ the first companion and the reference nilpotent companion $N$ differ by a last column of shift at least
$$
 \min_j\big((j-1)y+v(c_j)\big)\ge0.
$$
Both graded first relations are $Z^n$, coprime to the second. In the terminal weak group, eliminate from the last pivot into an upper unitriangular factor and a lower factor. The former gives the same Whittaker multiplier. A lower increment at distance $r$ from the diagonal has valuation at least $(r+1/2)y$. It stays weak all the way down the scalar cuts and is strict at $s$. Transport by R (7.4) thus gives identical evaluations, since the difference of companions pairs trivially with the increment. In the reverse graph the map on numbered powers is the same, and its extra phase pairs the same difference with an increment of shift at least $y/2$. The support, volumes and central sign involving only the second slot are common by R (7.9), (7.12)–(7.13) and the repeated version, pp. 128–130.

The forward translation acts inversely. Once divided by $d_0$, it is a norm unit at the meeting by the nilpotent first grade. It remains so back to the initial cut, since its nonconstant terms have strictly positive shift at every earlier cut. It commutes with the companion, preserves the projecting groups and characters and hence passes through the projectors. The reference action is trivial by taking its initial positive cut sufficiently small. The scalar $d_0$ contributes $\omega(d_0)^{-1}$ on the actual side. The remaining value is
$$
 \theta\left(1+\sum_{i=1}^m (d_i/d_0)B^i\right)^{-1}.
$$
For $y>1$ the increments have shift at least $i+1-is>s$. For $y=1$ this is precisely $\theta(f_D(x))^{-1}$. Errors of a full coefficient digit disappear.

In the reverse denominator the change of polynomial is $C=P_B(D)D^{-n}$. Its increment has shift at least $y$, so $C^{-1}$ acts by the strict character, also after passage through the weak factor. Its quadratic error is invisible. The resulting multiplier in the quotient is $\psi(\sum c_j\operatorname{tr}D^{1-j})$, with the $j=1$ term canceled by the reverse monic frame $\psi(m c_1)$. For $j>1$ all terms are invisible if $y>1$. At $y=1$ let
$$
 h_j=\overline{t^{j-1}c_j},\qquad
 \sum_{i\ge1}p_i(f)T^i=-Tf'(T)/f(T).
$$
The residue of $\operatorname{tr}((D^{-1}/t)^i)$ is $p_i(f_D)$ by the determinant identity, including repetitions. The result is (1) with
$$
 H(f)=\theta(f(x))^{-1}\,
 \psi_k\left(\sum_{j=2}^n h_j p_{j-1}(f)\right).                  \tag{2}
$$
The logarithmic derivative makes (2) multiplicative without division by any index in $k$.

## 4. Inversion and exhaustion

For $l\le j<n$ and $z\in k$ I get the particularly simple identity
$$
                 H(1-zT^j)=\psi_k(z a_{n-1-j}).                  \tag{3}
$$
Indeed $h_{j+1}=-a_{n-1-j}$ and only $p_j=jz$ can contribute to the indicated sum. Newton's identities give
$$
 \overline{\operatorname{tr}(x^{j+1})/t}=(j+1)a_{n-1-j}
$$
since the products of two nonleading coefficients have valuation at least two and each positive power trace through degree $n$ is divisible by $t$. The inverse strict character therefore contributes the coefficient $j+1$ and the derivative contributes $-j$. This calculation works also when either integer vanishes in $k$.

Nondegeneracy of the additive pairing in (3) reads all the coefficients. Formula (2) then reads $\theta$ on the entire field unit quotient. Thus these constructions are pairwise distinct up to unramified twist at fixed central restriction. Their count for that restriction is $(q-1)q^{b-1}q^{l-1}=(q-1)q^{n-2}$, the number of primitive characters of $G_n$. Taking all $q-1$ tame restrictions exhausts the local count in [Geometry-route §1](Geometry-route.md) since $\gcd(n,n-1)=1$. There is no nontrivial unramified self-twist. The $n$ centered lifts in one orbit vary $W$ by $z^{n-1}$ for $z^n=1$, which separates them.

Every irreducible polynomial with constant coefficient one of degree $d\le b$ is available as $f_D$. Use the unramified degree-$d$ minimal stratum of level one whose dual leading residue has the specified inverse orbit. Its degree is $d$ by regularity, so the simple type exists with residual multiplicity one. Products give all polynomials of degree at most $b$ with constant one. For $b<j<n$ put $r=j-b$. The ratio
$$
 \frac{(1+zT^r)(1+T^b)}{1+zT^r+T^b}=1+zT^j\bmod T^{j+1}
$$
has the required leading digit and uses only allowed factors even if $r=b$. Successively adjusting the leading digit generates $G_n$.

## 5. The binary specialization

For $k=\mathbf F_2$, $n=8$, take the notation of [S7-matrix](S7-matrix.md). Equation (2) gives
$$
 H(1+T)=U^{-1}(-1)^{1+a+b+c},\quad H(1+T^3)=V^{-1}(-1)^a,\quad
 H(1+T^5)=(-1)^b,\quad H(1+T^7)=-1.                              \tag{4}
$$
In particular three fixed irreducible tests suffice, with polynomials $1+T$, $1+T+T^2$, $1+T+T^3$. The first two recover the generators of degrees one and three by multiplication. The third, compared with $(1+T)(1+T^3)$ and removing the known fourth power $(1+T)^4$, supplies the fifth digit modulo higher terms. The sixth and seventh are already fixed by the third and last generators. Two tests of this form cannot suffice. On the quotient by the known last digit, the group modulo squares has dimension three over $\mathbf F_2$, so two elements admit a nontrivial annihilating character there. This minimality concerns the level-one normalized probes alone.
