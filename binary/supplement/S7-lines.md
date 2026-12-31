# Seven direct level-one tests on the 44 octic inductions

30 December 2026 · Both characteristics · Finite local calculation

Use [S7-octic](S7-octic.md) for the actual labels $(g,h,j,l,r)$, the polynomial $u^8=t(1+u^g+h u^4)$ of $L/F$, the line $\lambda$, and the centering twist $z$ with $z^8=\lambda(1+u^g+h u^4)$. Let $T/F$ be unramified of degree $f$, with residue field $k$, and $M=LT$. Let $\xi$ be the line on $T$ trivial on $t$ and on residue roots of unity, with
$$
 \xi(1+ta)=(-1)^{\operatorname{Tr}_{k/\mathbf F_2}(d\bar a)},\qquad d\in k^\times .
$$
Take the ordinary test $\operatorname{Ind}_{T/F}\xi$. I compute the pair root divided by the eighth power of the test root. Unramified induction on a virtual difference of dimension zero gives the same quotient on $T$ for the restricted large row against $\xi$.

## 1. Normalizations

The permutation of $M/T$ has determinant one and induction constant one. Indeed in equal characteristic use the even affine permutation and Deligne's orthogonal formula as in [S7-octic](S7-octic.md). This permutation has positive break $g/7<1$ and its defining Eisenstein data match by length-one transfer, which also preserves its induction constant with the compatible additive characters. This is the only induction constant used here. The character $\xi$ is quadratic and $W(\xi)^8=1$. The test root itself need not be one.

The line on $M$ is
$$
 \gamma=(\lambda\circ N_{M/L})(\xi\circ N_{M/T}).
$$
The additive conductor ideal exponent on $M$ is $1-g$ and the multiplicative conductor of $\gamma$ is $N=9-g$ by the break change at $g/7$, or by the last digit below. The raw Tate argument is $u^{-8}$. Its exterior multiplier is one since $\lambda(u)=1$ and $N_{M/T}u=-t$. The unramified centering multiplier is $z^{8f}$, since the ground pair Swan is $8f$. In particular this shift is not $z^{7f}$.

## 2. Calculating the two norms

Work on units $V=\sum_{i=0}^{N-1} V_i u^i$, $V_i\in k$, $V_0\ne0$. Since $v_M(2)\ge8$ in mixed characteristic, multiplication here uses $k[u]/u^N$. Compute the unramified norm by multiplying the $f$ Frobenius conjugates of the coefficients modulo $u^{N-1}$, sufficient for $\lambda$. For the ramified norm remove the residue root of unity and factor successively
$$
 V/V_0=\prod_{i=1}^{N-1}(1+b_i u^i)\pmod{u^N}.
$$
Then the first principal digit of its norm to $T$ is
$$
 D(V)=\sum_{\substack{1\le i<N\\i\ \mathrm{odd}}}
       \left(\sum_{\substack{s\in\{8,8-g\}\\i\mid s}}b_i^{s/i}
                          +h\,\mathbf 1_{i=1} b_i^4\right).         \tag{1}
$$
For a proof, introduce the formal variable $t$ first in the universal polynomial for the norm of $1+b u^i$. At $t=0$ every root is zero, so the constant term is one. In the linear coefficient of $t$, Newton's identities give the power sum of index $s$ equal to $s$ times the coefficient of the term of weight $s$, for $s\le8$, and zero for $s>8$. The logarithm of the norm in characteristic zero therefore gives a coefficient $\pm i b^{s/i}$ for each divisible weight, with the coefficient $h$ for weight four. This is an identity of integral polynomial coefficients before reduction, so reduction to $k$ retains precisely (1). Higher unit digits do not contribute by the induced conductor, or by the same single-digit computation for $i\ge N$. In particular at $i=N-1=8-g$ the digit is $b_i$, because $8-g$ is one of $7,5,3$. This proves the asserted conductor directly.

## 3. Tate evaluation

Let $\tau_i=\overline{\operatorname{Tr}_{M/T}(u^{-i})}$ for $0\le i\le8$. These traces are integral by the reciprocal polynomial $Z^8+Z^{8-g}+hZ^4-t^{-1}$. The only denominator encountered in Newton's identities is $8/t$, with residue zero even if $v_F(2)=1$. Hence $\tau_0=0$ and
$$
 \tau_i=\mathbf1_{i=g}+\tau_{i-g}+h\tau_{i-4}\quad(1\le i\le8)
$$
with negative indices zero. Thus the additive value at the Tate argument times $V$ is the absolute sign of $\sum_i V_i\tau_{8-i}$.

Write $N=2s$. For $s\le j_0<N$ find $\beta_{j_0}$ by
$$
 \gamma(1+a u^{j_0})=(-1)^{\operatorname{Tr}_{k/\mathbf F_2}(\beta_{j_0}a)}.
$$
Averaging on the high half of the units leaves a single coset determined by
$$
 \sum_{i=0}^{N-1-j_0} V_i\tau_{8-i-j_0}=\beta_{j_0}.
$$
Indeed the last coefficient in each equation is $\tau_g=1$, and $V_0=d$. Take the unspecified high digits zero. The averaging cardinality cancels the Tate normalization because $N=2s$. The resulting quotient is exactly
$$
              z^{8f}\gamma(V)^{-1}
                  (-1)^{\operatorname{Tr}_{k/\mathbf F_2}\sum_i V_i\tau_{8-i}}.
$$
No equal-characteristic differential is being substituted for a mixed-characteristic additive character.

## 4. Reading the answers

[S7_lines.py](S7_lines.py) takes one regular digit from each orbit of degree one through four. For each of the 44 labels, all seven answers agree with a unique split character of [S7-upper (4)](S7-upper.md) on the corresponding polynomials $\prod_i(1+T/d^{2^i})$. The coefficients read this way are $(a,b,c)=(1,r,j\bmod2)$ at $g=1$, $(0,0,1)$ at $g=3$, and $(0,0,0)$ at $g=5$. They agree with the independent lower calculations and the eighth powers of the standard roots. [The table](swan-seven.csv) gives the remaining unit values $U,V$ as exponents modulo eight.

The seven regular cases suffice for the direct identification here. The unrestricted higher-test theorem in [S7-fourier](S7-fourier.md) uses equal characteristic.
