# The exceptional binary row by a finite Fourier transform

Research proof for review · 30 December 2026

Let $F$ have residue field $\mathbf F_2$, uniformizer $t$ and additive character $\psi$ of conductor ideal $\mathfrak p$. Take $n=2m$ a power of two, $m\ge4$. Use [the type and count](Second-layer.md) giving exactly one inertial class of Swan two and torsion number one. I compute the center and standard epsilon value $W$ at $1/2$ on a self-dual lift.

## 1. Two parity signs

Use the complete ideal chain of the totally ramified degree-$n$ parameter in [Second-layer §2](Second-layer.md), with $e_{i+n}=te_i$ and chain shift $\delta e_i=e_{i+1}$. Write $\mathfrak P^j$ for shifts by at least $j$ steps and $U^j=1+\mathfrak P^j$ for $j\ge1$. The leading multiplication on the stratum, of degree $-2$, can only be $\delta^{-2}$ on grades. Every nonzero grade entry is one.

In the extended maximal simple type $J^1=U^1$ since the last critical index is one with predecessor of index two, so both weak cuts are one. On $U^2$ the type acts by the strict half-index formula
$$
 1+Y\longmapsto\psi(\operatorname{tr}(\delta^{-2}Y)).
$$
See [R 16.1](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=87) and [Bushnell §§4, 9](https://maths.dur.ac.uk/events/Meetings/LMS/2011/GRAF11/papers/bushnell.pdf#page=10). The residue quotient of the field units is trivial. Its prime and $\delta$ differ by a chain automorphism, necessarily in $U^1$ here. Thus the extended group is $H=\langle\delta\rangle U^1$, and the inducing representation $\Lambda$ is irreducible on $U^1$ by the Heisenberg construction.

Let $X_i$ send $e_i$ to $e_{i+1}$ periodically and kill all other residue indices. Put $A(x)=\Lambda(1+\sum x_i X_i)$ for binary digits lifted to zero and one. Since $U^3$ acts trivially,
$$
 A(x)A(y)=(-1)^{\sum_i x_{i+1}y_i} A(x+y).
$$
Carries have degree at least $n+1$. Thus $A_i=\Lambda(1+X_i)$ are involutions anticommuting at neighbors modulo $n$ and commuting otherwise. They generate the action with scalars. The products over even and odd positions are scalar signs, equal since $\delta$ interchanges them.

Both signs are **negative**. Otherwise the commuting even generators have a common fixed vector. Each odd generator flips two adjacent even eigenvalues, giving all sign patterns with fixed product. Let $N$ be the unipotent radical of shears from even span to odd span. On $N\cap H=N\cap U^1$ this vector is fixed. Its grade-one action uses only even generators and the remaining shear has no grade-two term. The matrix coefficient from this unit vector on the inducing coset in compact induction is one on $N\cap H$ and zero on the rest of $N$. Its integral over $N$ is positive, contradicting vanishing of the Jacquet module, which implies that a sufficiently large compact open subgroup of $N$ averages this vector to zero.

## 2. A self-dual lift

Let $f_j$ be the coordinate vectors in $\mathbf F_2^m$ with cyclic indices. Put $S f_j=f_{j+1}$. On the orthonormal basis $|v\rangle$ indexed by binary strings of odd weight use
$$
 E_j=A_{2j}:\ |v\rangle\mapsto(-1)^{v_j}|v\rangle,\qquad
 O_j=A_{2j+1}:\ |v\rangle\mapsto(-1)^{[j=0]} |v+f_j+f_{j+1}\rangle.
$$
These satisfy the relations with both negative signs. The even simultaneous eigenspaces are permuted transitively by the odd operators and the stabilizing products are scalar. Any eigenvector thus generates one vector per weight. The indicated phases are possible because the only relation among the adjacent flips is their full product.

Represent $\delta$ by the real orthogonal operator $T$ implementing $E_j\mapsto O_j$ and $O_j\mapsto E_{j+1}$. Take $T|f_0\rangle$ the positive normalized uniform sum of all odd strings. It has the required odd eigenvalues. The rule $T O_j=E_{j+1}T$ determines all columns consistently since the two full products are $-1$. It gives $TE_j=O_jT$ by the commutation relations. The columns are orthonormal by distinct eigenvalues. The row at $f_1$ is constant positive by the rule for $T O_j$, so $T^2|f_0\rangle=|f_1\rangle$.

Set $B|v\rangle=(-1)^{v_0}|Sv\rangle$. It implements the two-step shift on both sets of generators, so $T^2=-B$ by the value at $f_0$. Also $B^m=-I$ by odd weight. Hence $T^{2m}=-I$. Changing the scalar of the original intertwiner to $T$ is an unramified twist since $\det\delta$ has valuation one. The resulting $\pi_0$ is self-dual by the orthogonal model and has unramified quadratic center $\eta$ by the action of $t$. The only self-dual choices are $\pi_0,\pi_0\eta$ by torsion one.

## 3. The standard value

Use the Godement–Jacquet convention of [Standard §2.1](Standard.md). On $U^2$ take the inverse scalar character as test function, zero elsewhere. A unit coefficient from the inducing space makes the direct integral positive. The trace dual of $\mathfrak P^2$ is $\mathfrak P^{-1}$ by chain coordinates. The Fourier transform is a positive volume times $\psi(\operatorname{tr}Y)$ on $\delta^{-2}+\mathfrak P^{-1}=\delta^{-2}U^1$ and zero elsewhere. In the dual integral this sign cancels the scalar on the inverse coefficient from the grade-two part. The shift $-2$ and the grade-one part after that shift have zero trace with our digit representatives. The cosets modulo $U^2$ have equal volume. Thus the operator giving the phase is a positive multiple of
$$
 2^{-m}\sum_x A(x)^{-1}T^2.
$$
Write $x_{2j}=a_j$, $x_{2j+1}=b_j$. By the multiplication rule
$$
 A(x)^{-1}|v\rangle =
 (-1)^{\sum_j a_{j+1} b_j + \sum_j a_j v_j+b_0}
 |v+b+Sb\rangle .
$$
Summing over $a$ forces $b_j=v_{j+1}$. Thus the normalized sum before $T^2$ is $B^{-1}$. The operator is $-I$ and unitarity gives
$$
 \boxed{\omega_{\pi_0}=\eta,\qquad W(\pi_0)=-1.}
$$
This calculation works in either field characteristic.

## 4. Orientation

Let $D_m$ on the matrix side have Swan one, center one and standard root one. It is self-dual by the affine description and duality. By [Second-layer](Second-layer.md) the pair excess is $2m-1$. The functional equation gives $W(\pi_0\times D_m)^2=1$, since the central characters give no sign at $-1$. Of the two self-dual choices exactly one gives $+1$, since twisting by $\eta$ changes this by $(-1)^{2m-1}$. Select this one. Both choices have the same standard value.

For $\nu_z(t)=z$ with $z^{2m}=-1$ the twist has center one and values
$$
 W(\pi_0\nu_z)=-z^2,\qquad W((\pi_0\nu_z)\times D_m)=z^{2m-1}.
$$
Selection by the pair value is effective by [Local computation](Local-computation.md). I do not need the initial sign for the arbitrary choice of $T$ before this selection.
