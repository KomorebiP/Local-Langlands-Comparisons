# Three tests suffice at rank eight and Swan five

30 December 2026 · Consequence of the factor formulas

Fix a field with residue field $\mathbf F_2$, the uniformizer and the additive character of conductor ideal $\mathfrak p$ as in [Binary-five](Binary-five.md). Work on the 128 centered classes of rank eight and Swan five. A test here is one irreducible Weil parameter of rank at most four, or one supercuspidal of such a rank on the matrix side. I count the standard factor as the test by the trivial character. This is a statement about this restricted set of inputs.

**Proposed sharp bound.** Three fixed tests suffice. Two fixed tests give at most 96 distinct ordered pairs of answers. Even the collection of *all* tests except the cubics of Swan two gives just 96 distinct answer vectors. In particular the smallest possible maximum test rank is three.

The matrix statement follows from [S5-matrix](S5-matrix.md) and [S5-deep](S5-deep.md) alone. The arithmetic statement uses the corresponding arithmetic formulas. Neither requires first invoking the general local converse theorem.

## 1. Explicit reconstruction

Take the trivial character, the line $\chi$ with $\chi(t)=1$ and unique nonzero break-one digit, and the cubic $B(i)$ of [S5-arith §1](S5-arith.md). Write $W$ for the first value and put
$$
 h=\frac{W(X\times\chi)}{W(\chi)^8},
 \qquad q=\frac{W(X\times B(i))}{W(B(i))^8}.
$$
Here $\times$ means tensor on the arithmetic side. The inverse leading digit of $\chi$ is one, so
$$
 h=(-1)^{a+b},\qquad q=U^{-1}i^{b-1}(-1)^{b(1+a)}.
$$
Recover the bits $a,b$, then the unit $U$ and prime value $z$ by
$$
 (-1)^a=q^4,\qquad (-1)^b=hq^4,\qquad
 U=q^{-1}i^{b-1}(-1)^{b(1+a)},\qquad z=\big((-1)^a W\big)^{13}.
$$
Indeed $z^{64}=1$ and $5\cdot13\equiv1\bmod64$. Replacing $i$ by $-i$ everywhere gives the other choice of a single cubic. Thus the two nontrivial test values determine the inertial family. The standard value fixes its lift. Given a common, possibly nontrivial, determinant or center, first center by the same unramified twist on both sides. The exponents $5,8,16$ give the corresponding change of these three values.

## 2. Why cubics of Swan two are necessary

Ranks one through four have no test of level $5/8$. Every smaller level has value $W^r g$ up to a test-dependent scalar, where $g$ depends only on $a,b,U^2$. At the larger levels other than $2/3$ the entire row dependence is a function of the two bits. All exponents are independent of the row and all Euler factors are trivial. These statements apply to full factors including their dependence on the spectral variable. Changing the additive character adds no distinction because all centers here are the same.

For $a=0$ keep $b,W$ fixed and exchange $U$ and $-U$. Both choices exist because $W^8=U^{10b}$ is unchanged. All the answers in the preceding description coincide, including those for cubic tests at other Swan numbers. This forms 32 disjoint pairs of lifts. Hence the number of answer vectors is at most $128-32=96$. It is exactly 96. Already $W$ and the character $\chi$ give both bits, since $W^{32}=(-1)^a$ and $h=(-1)^{a+b}$. For $a=1$ the known $W^8=U^{5(1+2b)}$ determines $U$ uniquely, and for $a=0$ the quadratic test $D$ gives $U^2$. Thus all tests through rank two attain the same 96 vectors. With only rank-one tests the exact number is 88. Indeed the data are just $(W,h)$, since the deeper line quotients are one. There are eight choices of $(W^8,h)$ at $a=1$, one at $(a,b)=(0,0)$ and two at $(0,1)$, each with eight lifts of the standard value.

## 3. Optimality of three tests

Any successful pair would have to include a cubic of Swan two. That test has shift exponent 16, hence sees none of the eight centered shifts. A second test with even shift exponent would still miss at least the sign shift and give at most 64 distinct answers. An odd exponent requires a shallower test of odd rank. Its only row dependence is $W$ or $W^3$, equivalent since $W$ has order dividing 64.

For a fixed cubic write $v=i$ or $-i$. Each inertial signature $(W^8,q_v)$ permits exactly eight choices of $W$. I count the signatures directly.

* When $a=0,b=0$ the value $W^8$ is one and the four values $q_v$ run through the fourth roots. For $a=0,b=1$, the two real $U$ give values already present. The two imaginary $U$ give $W^8=-1$ and two new signatures. This gives six signatures.
* When $a=1$, put $U=\zeta^j$, $\zeta=\exp(2\pi i/8)$ and $j$ odd. Write $v=\zeta^s$ with $s=2,6$. At a given $W^8$, the label $j$ at $b=0$ corresponds to $3j$ modulo eight at $b=1$, since $3^2=1\bmod8$. The two cubic exponents are $-j-s$ and $-3j$. They coincide precisely when $2j=s\bmod8$, which holds twice. Thus this case gives six signatures too.

This proves the sharp upper bound $12\cdot8=96$ for a pair and exhibits a pair attaining it. For example with $v=i$ the two families $M_{1,0},M_{1,1}$ agree at equal $W$ on the cubic and every shallower test. Their $\chi$ values are opposite.

The [finite check](s5_checks.py) evaluates all 91 pairs of the 14 listed patterns after removal of test-dependent constants, including some redundant columns. It also applies the inverse formulas to each lift with both choices of cubic. This verifies combinatorics once the factor formulas hold. Separation by three tests alone would not prove that the remaining factors agree.
