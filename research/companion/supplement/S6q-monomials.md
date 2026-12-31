# Monomial quartics against the two monomial tests at pair Swan 24

30 December 2026 · Arithmetic calculation for review

Let $F$ have binary residue field and $E/F$ be unramified quadratic with $k=\mathbf F_4$. I use the coherent digits of [S6p-assembly §1.2](S6p-assembly.md). In equal characteristic take
$$
 u^4=t(1+ju),\qquad v^4=t(1+v),\qquad K=E(u),\qquad L=E(v).
$$
For $j\in k^\times$ take $\beta$ on $K$ trivial on $u$ and residue units, of break two with
$$
 \beta(1+xu)=\ell(x),\qquad \beta(1+xu^2)=\Psi(hx),\qquad
 h=cj,\qquad \Psi(x)=(-1)^{\operatorname{Tr}_{k/\mathbf F_2}(x)} .
$$
Use $A=(\operatorname{Ind}_{K/E}\beta)\tau\nu_z$, where $\tau$ is a residue character trivial at $t$ and $\nu_z$ is unramified of value $z$ on $t$. Center $X=\operatorname{Ind}_{E/F} A$ by $\det X(t)=1$, equivalently $z^4=\ell(j)$ by [S6-two §7](S6-two.md). Take the two tests $C_\pm$ of [S6-wild §1](S6-wild.md), **shifted to determinant one**, and use the ordinary tensor.

For $c\ne1$ I obtain
$$
 \boxed{
 W_F(X\otimes C_\pm)=W_E(A\otimes C_\pm|_E)
  =\tau(c)\begin{cases}
     1,&j=1,\\
     -1/\ell(c),& j=c,\\
     \pm i/\ell(1),& j=c^2 .
   \end{cases}
 }                                                               \tag{1}
$$
The variables $j,c,\ell$ are $a,c,\ell$ in the matrix notation. One can fix either nonbinary value of $c$ by Frobenius. The three rows then have twelve families each, from four choices of $\ell$ and three of $\tau$. This covers 72 entries. Equation (1) agrees term by term with [S6q-matrix §1](S6q-matrix.md) at $b=1$, $m=\mp i$, $\xi=\tau$. The other monomial leading coefficient is treated in [S6q-monodrop](S6q-monodrop.md).

## 1. Twists, line conventions and induction constants

Compute first before either unramified shift and without $\tau$. For the binary inducing line with prime value one and value $p=\pm i$ at $1+v$, write $\gamma$ for its norm pullback to $L$. It is trivial at $v$ and on residue units. Its values are
$$
 g(x)=\gamma(1+xv)=p^{\operatorname{Tr}x}(-1)^{[x\ne0]},
 \qquad \gamma(1+xv^2)=\Psi(x).
$$
Indeed the norm of the first unit has first two digits $\operatorname{Tr}x$ and $x^3$. The unshifted test determinant at $t$ is $-p^{-1}=p$. Its four-letter permutation has Frobenius sign $-1$ by squaring on the three nonzero translations, and inertia is even. The inducing line takes $t=v^4/(1+v)$ to $p^{-1}$. Thus the test shift at $t$ is $w$ with $w^4=p^{-1}$. Its restriction to $E$ has value $w^2$.

All roots here use the constant-coefficient sign and trace pullbacks. The pair Swan over $E$ is twelve by [S6-two §§4–5](S6-two.md). The unramified quadratic induction constant disappears to the sixteenth power. Consequently the two shifts contribute
$$
 z^{12} w^{24}=-\ell(j)^3.                                        \tag{2}
$$

Work in the product algebra $K\otimes_E L$. On a factor $H$ write
$$
 \lambda=(\beta\circ N_{H/K})(\gamma\circ N_{H/L}).
$$
Mackey restriction and the tensor induction identity reduce the root to the product of the roots of these lines with trace additive characters. Indeed the product of the induction constants is the root of the permutation representation on all sixteen pairs. This is orthogonal with determinant one by even multiplicities and has root one by [Deligne (1.4)–(1.5)](https://publications.ias.edu/sites/default/files/Number26.pdf#page=3) in characteristic two. This argument applies also to the lower conductor cases of S6q-monodrop.

Let $x$ be a prime of $H$ and write $\mathrm dt/t=x^D f(x)\,\mathrm dx$ with $f$ a unit. For line conductor $n>0$ the normalized Tate sum is
$$
 2^{-n}\lambda(x)^{n+D}
 \sum_{P\in (k[x]/x^n)^\times}\lambda(P)^{-1}
     \Psi([x^{n-1}]f(x)P).                                      \tag{3}
$$
This uses $\psi_H(y)=\Psi(\operatorname{res}(y\,\mathrm dt/t))$. An added $\tau$ acts on each summand by $\tau(N_{H/E}(x^{n+D}/P))$. On averaging over $1+x^{\lceil n/2\rceil}O_H$ a term survives exactly if
$$
 \lambda(1+b)=\psi_H(x^{-n-D}P b)\qquad(b\in x^{\lceil n/2\rceil}O_H).
$$
It specifies $P$ modulo $x^{\lfloor n/2\rfloor}$. The remaining normalized sum has one term for even $n$ and four terms with multiplier $1/2$ for odd $n$.

## 2. Two different quartic fields

Suppose $j\ne1$ and set $d=1+j$, $e=1+c$. The element $x=v/u+1$ satisfies
$$
 x^4=\frac{u}{1+ju}(d+x)=v(d+jx+jx^2+jx^3).
$$
The first equation is Eisenstein. The product algebra is therefore a totally ramified field $H$ of degree sixteen with prime $x$. Directly
$$
 u=\frac{x^4}{d+x+jx^4},\qquad
 \frac{\mathrm dt}{t}=\frac{j x^4\,\mathrm dx}{(d+x+jx^4)(d+x)}.
$$
Here $D=4$. The two prime norms are $du/(1+ju)$ and $dv$. On $1+x^4 O_H$ one has
$$
 \lambda(1+b)=\psi_H((cu^{-3}+v^{-3})b).                           \tag{4}
$$
In fact each relative different has exponent four by the displayed minimal equations. The trace of $b$ has relative valuation at least two. In the second elementary sum of its four conjugates the term at relative valuation two vanishes because the leading residues agree and the multiplicity six is even. This also follows by subtracting the multiple of $u$ or $v$ matching the initial residue of $b$. Higher terms have valuation at least three. Thus both norms reduce to one plus trace through their second digit. On the respective second digits the coefficients $cu^{-3}$ and $v^{-3}$ give exactly the required trace signs since $\mathrm dt/t=j\,\mathrm du/(1+ju)=\mathrm dv/(1+v)$.


As $e\ne0$ the coefficient in (4) has valuation $-12$. Thus $n=8$ and the surviving representative can be taken as
$$
 P=(d+x)^3(e+x).
$$
Indeed $x^{12}(cu^{-3}+v^{-3})$ agrees modulo $x^4$, since $(1+x)^{-3}\equiv1+x\bmod x^4$. The additive sign in (3) is one. Modulo $x^8$ the product $fP$ is $j(d+x)(e+x)+j^2x^4(e+x)$, with no seventh coefficient. The exterior factor $\lambda(x)^{12}$ is one because all values have order dividing four. The $\tau$ factor is $\tau(e^{-16})=\tau(c)$ by the constant digit $e$ of $P$ and the exponent twelve on the prime.

For $a=d,e$ both nonbinary the two minimal equations give
$$
 N_{H/K}(x+a)=a\left(1+\frac{u(1+d/a)}{1+ju}\right),
 \qquad N_{H/L}(x+a)=a(1+(d/a)v).
$$
If $j=c$, $P$ is a fourth power, so the unshifted root without $\tau$ is one. If $j=c^2$, then $d/e=j$, $h=1$. Removing the residue units, the two norms of $P$ through the second digit are
$$
 1+cu+u^2,\qquad 1+cv+cv^2 .
$$
Their values are $\ell(c)$ and $p$. Thus the unshifted root without $\tau$ is $(p\ell(c))^{-1}$. In this row $\ell(c)\ell(j)=\ell(1)$ by the multiplication law
$$
 \ell(a+b)=\ell(a)\ell(b)\Psi(hab),                               \tag{5}
$$
since $\Psi(1)=1$. Applying (2) proves the final two rows of (1).

## 3. One quartic field and two orbits

Now $j=1$ and $e=1+c$. The two factors are the diagonal $H=K$ with $u=v$ and the off-diagonal field $H=M$ with prime $x$ and equations
$$
 v=u(1+x),\qquad x^3=u/(1+u)=v(1+x+x^2),\qquad
 \mathrm dt/t=\frac{x^2}{1+x^3}\,\mathrm dx.
$$
Indeed the first quartic equations give the diagonal solution and this Eisenstein cubic over $K$. The prime norms from $M$ are $u/(1+u)$ and $v$.

On the diagonal $D=0,n=3$ with prime $u$. The stationary units are $e(1+bu)$, $b\in k$, by the second digit. With $L_0(b)=\ell(b)g(b)$, formula (3) gives
$$
 W_{\rm diag}=\frac12\sum_{b\in k}\Psi(e(1+b))L_0(b)^{-1}.
$$

Off the diagonal $D=2$. On $1+x^4 O_M$ equation (4) continues to hold. The relative extensions are tame cubic, so the trace has valuation at least two and higher norm terms at least three. The coefficient in (4) has valuation $-9$, giving $n=7$. Modulo $x^3$ its product with $x^9$ is $e+x$. Take $P=(e+x)(1+bx^3)$ for the four terms. The additive sign is again $\Psi(e(1+b))$. The two norms of $e+x$ are $(1+u)^{-1}$ and $1$, using $e^2+e+1=0$. Those of $1+bx^3$ are
$$
 1+bu+(b+b^2)u^2,\qquad 1+bv+(b+b^2)v^2
$$
through the second digit. The first follows by cubing. In the second the trace of $x^3$ is $v+v^2+v^3$ and the second elementary sum of its three conjugates is $v^2$ modulo $v^3$, by their common leading residue. Hence $x^9/P$ has first norm, after removal of $u^9$, equal to $1+bu+bu^2$ through the second digit. Its second norm has $\gamma$-value $g(b)^{-1}$ since $\operatorname{Tr}(b+b^2)=0$. Formula (3) gives
$$
 W_{\rm off}
  =\frac12\sum_{b\in k}\Psi(e(1+b)+cb)\ell(b)g(b)^{-1}
  =\frac{\Psi(e)}2\sum_b L_0(b)
$$
by $g(b)^2=\Psi(b)$. Both stationary residues are $e$, and the prime exponents three and nine remove the tame contribution there. Thus the product receives the same $\tau(e^{-16})=\tau(c)$ as in §2.

By (5) and its version for $g$, $L_0(b+1)=L_0(b)L_0(1)\Psi(eb)$. Translating the diagonal sum by one gives $W_{\rm diag}=L_0(1)\overline{W_{\rm off}}$. Their product is $L_0(1)=-\ell(1)$, since $g(1)=-1$. After (2) this proves the first row.

## 4. Transfer and finite check

The identities transfer to mixed characteristic by [Dyadic §4](Dyadic.md) since the original representations and their tensors have largest break below one. The arithmetic labels over $E$ are preserved by the probes in [S6p-tower §3](S6p-tower.md), and $\tau$ is the residue part of the determinant. The test signs mean the transported binary labels. Equivalently the binary first-unit sign can be read from the quartic standard invariant, as checked in [S6q-monodrop §1](S6q-monodrop.md). No identification of the high-conductor auxiliary lines across characteristics is needed.

[S6q_monomials.py](S6q_monomials.py) sums **all** unit classes of conductors three, seven and eight by multiplication determinants, retaining the residue before evaluating each twist. It checks (1) for the 72 entries and all their Frobenius mates independently of the stationary representatives.
