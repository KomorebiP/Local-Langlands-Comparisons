# Octic arithmetic rows against the two nonselfdual Swan-three quartics

Equal-characteristic calculation for review · 30 December 2026

Let $F=\mathbf F_2((t))$, use the constant-coefficient sign and its trace pullbacks, and put $\zeta=e^{2\pi i/8}$. Write $W$ for the central epsilon value. For $g=1,3$ put
$$
 L=F(u),\quad u^8=t(1+u^g),\quad H=F(x),\quad x^4=t(1+x),\quad K=LH.
$$
Let $X=\operatorname{Ind}_{L/F}\lambda$ and $Y=\operatorname{Ind}_{H/F}\beta$. Use $\lambda(u)=\beta(x)=1$, $\beta$ of conductor three with $\beta(1+x)=\pm i$, and the following choices on $L$.

| $g$ | Conductor of $\lambda$ | $\lambda(1+u)$ | $\lambda(1+u^3)$ |
|---|---:|---|---|
| 1 | 5 | $\zeta^r,\ r=1,3,5,7$ | $\pm1$ |
| 3 | 3 | $\pm i$ | $1$ |

I obtain for both quartic tests
$$
 \frac{W(X\otimes Y)}{W(Y)^8}
 =\begin{cases}
 \lambda(1+u)\lambda(1+u^3)&g=1,\\
 1&g=3,
 \end{cases}
 \qquad
 \frac{W(X\nu_z\otimes Y)}{W(Y)^8}
 =\begin{cases}
 -\lambda(1+u^3)&g=1,\\
 1&g=3,
 \end{cases}
$$
where the second equality uses $z^8=\lambda(t)^{-1}$, $\nu_z(t)=z$. The ratio is unaffected by unramified shifts of $Y$. In particular, in the matrix labels of [S5-matrix](S5-matrix.md), the required sign $(-1)^b$ from [S5-deep](S5-deep.md) is negative precisely when $g=1$ and $\lambda(1+u^3)=1$.

## 1. Induction to a single field

The reciprocal polynomial gives $\psi_H$ by the differential $\mathrm dx/(1+x)$, using the trace-residue rule of [Eight-arithmetic §6](Eight-arithmetic.md). In the Tate sum at $x^{-3}$ the four units $1+Ax+Bx^2$ give
$$
 W_H(\beta)=2^{-3/2}\sum_{A,B=0,1}
   \beta(1+x)^{-A}(-1)^{B+1+A+B}
 =(-1+\beta(1+x)^{-1})/\sqrt2.
$$
The permutation induction constant is a sign by [Deligne (1.4)–(1.5)](https://publications.ias.edu/sites/default/files/Number26.pdf#page=3) in characteristic two and the functional equation, so $W(Y)^8=1$.

Put $y=x/u^2+1$. For $g=1$ one has $y^4=u+u^2y/(1+u)$ and $\pi=y$ is a prime of $K$. Indeed $y$ has positive valuation by the residue equation and then $v_L(y)=1/4$ in the valuation extended from $L$. For $g=3$ use
$$
 \pi=y^2/u+1,\qquad
 y=\pi^2(1+u^3)+u+u^3,\qquad u=y^2/(1+\pi).
$$
Here $y^4=u^2(1+y+u)/(1+u^3)$ first gives $v_L(y)=1/2$, and the second equation gives $v_L(\pi)=1/4$. Thus $[K:L]=4$ in both cases and $K=\mathbf F_2((\pi))$. The tensor is the single induction of
$$
 \chi=(\lambda\circ N_{K/L})(\beta\circ N_{K/H}).
$$
The permutation representation of $K/F$ is the tensor of the two permutation representations, hence has trivial determinant by the even dimensions. Deligne's formula makes its induction constant one. Thus the raw ratio is $W_K(\chi)$.

For the centering, the octic permutation has trivial determinant. One way to see this is to split its defining equation over $L$ after adding a seventh root $q$ of $t u^{g-1}$ and constants $\mathbf F_8$. Indeed the seven nonzero root differences divided by $q$ have separable residue equation $Z^7=1$ since $v_L(q)=(7+g)/7>1$. The splitting field is tame over $L$, so the wild inertia image on the eight roots acts regularly. The tame action on the root differences contains cyclic multiplication of order seven on the nonzero residues, by the degree of the required ramification over $L$. Thus all nonidentity elements of the regular wild group are conjugate under that action. They all have order two and this group is elementary abelian. The normalizer acts by affine maps in dimension three over $\mathbf F_2$, all even as in [S3-fields §2](S3-fields.md). The induction determinant at $t$ is consequently $\lambda(t)$.

## 2. One surviving unit in each sum

Use $\mathrm dt/t=D(\pi)\mathrm d\pi$ with
$$
 D=\frac{u^{g-1}}{1+u^g}\frac{\mathrm du}{\mathrm d\pi}.
$$
Its order $d$ is eight for $g=1$ and twelve for $g=3$. Put $n=24-d$, $J=\pi^{-d}D\bmod\pi^n$. The coefficients are
$$
 J=1+\pi^8+\pi^9+\pi^{10}\quad(g=1),\qquad J=1+\pi^6\quad(g=3).
$$
For a unit $U$ the additive sign at $\pi^{-24}U$ reads the coefficient of $\pi^{n-1}$ in $UJ$.

Here are the norm data, with exponents taken on the indicated residue unit generators. For $g=1$ a pair $(i,j)$ in the $L$ column means $(1+u)^i(1+u^3)^j\bmod u^5$. For $g=3$ a single exponent $i$ refers to $(1+u)^i\bmod u^3$. In the $H$ column the exponent is for $(1+x)\bmod x^3$.

| $g$ | $U$ | $N_{K/L}U$ | $N_{K/H}U$ |
|---|---|---|---|
| 1 | $1+\pi^{10}$, $1+\pi^{14}$, $1+\pi^{15}$ | $(0,0)$ | 2 |
| 1 | $1+\pi^{11}$ | $(4,0)$ | 2 |
| 1 | $1+\pi+\pi^5$ | $(7,1)$ | 2 |
| 3 | $1+\pi^6$, $1+\pi^7$ | 2 | 2 |
| 3 | $1+\pi^{11}$ | 0 | 2 |

All unlisted $1+\pi^j$ for $n/2\le j\le23$ have both norms trivial to the stated precision. Digits $j\ge24$ are invisible by the elementary symmetric valuation bound, since $24/8=3$ and $24/4=6$. This proves that $\chi$ has conductor $n$. The exterior character at $\pi^{24}$ is trivial by the orders of the two characters.

Average the Tate sum over the units of depth $n/2$. The surviving unit modulo $\pi^{n/2}$ satisfies
$$
 \chi(1+\pi^j)=(-1)^{[\pi^{n-1-j}]UJ}
 \qquad(n/2\le j<n).
$$
These equations suffice because products of two increments have valuation at least $n$. There is a unique solution since $J$ is a unit. It is $U=1+\pi+\pi^5$ for $g=1$ and $U=1$ for $g=3$. The respective additive signs are $-1$ and $1$. The size of the surviving subgroup cancels the Tate normalization. For $g=1$ the negative additive sign cancels $\beta(1+x)^{-2}=-1$, leaving exactly $\lambda(1+u)\lambda(1+u^3)$. The other result is one. The shift exponent of the induction is $n+d=24$, so centering multiplies this by $\lambda(t)^{-3}=\lambda(1+u^g)^3$, giving the two stated signs.

## 3. Finite verification

For a direct reconstruction of the table, start $u=0$ and iterate the equations of §1 to degree 48. At $g=1$ use $u=\pi^4+u^2\pi/(1+u)$. At $g=3$ substitute the expression for $y$ into $u=y^2/(1+\pi)$. Each iteration gains at least one digit. Recover $x=u^2(1+y)$ and differentiate. To compute a norm modulo $p^m$ for $p=u,x$, put $e=v_K(p)$. Reduce the columns $U\pi^i$, $0\le i<e$, successively on the triangular basis $p^j\pi^i$ in order of increasing $ej+i<em$. The determinant over $\mathbf F_2[p]/p^m$ is the required norm. The survivor $1+\pi+\pi^5$ modulo $\pi^{16}$ is the product of $1+\pi^j$ for $j=1,5,6,7,8,9,10,13,14$.

The [standard-library script](S5m_octic.py) verifies these digit claims and independently sums over the full sets of 32,768 and 2,048 Tate units using the same norm and differential data. Each output row lists the exponents of $\lambda(1+u),\lambda(1+u^3),\beta(1+x)$ modulo eight, the four integer coordinates of the unnormalized sum in the basis $1,\zeta,\zeta^2,\zeta^3$, and the raw and centered phase exponents modulo eight. These calculations verify the finite arithmetic and leave the application of the induction and local-constant identities to mathematical review.
