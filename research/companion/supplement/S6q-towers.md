# Equal-level phases of the quartic towers against the two tower tests

30 December 2026 · Arithmetic argument for review

Use $F,E,k=\mathbf F_4$ and $R_{r,e}$ as in [S6-two §§1–3](S6-two.md), with prime $t$ and the trace additive character on $E$. Let $i=0,1$ and take the symplectic binary test $R_i$ of [S6-wild §2](S6-wild.md), so $R_i|_E=R_{1,i}$ for the compatible lifts. Write
$$
 A=R_{r,e}\tau\nu_z,\qquad X=\operatorname{Ind}_{E/F}A,
$$
where $\tau$ is a residue character on $E$ trivial at $t$, and $\nu_z(t)=z$. Thus $\tau=(\det A)|_{k^\times}$, and centering $X$ means $z^4=1$. Require the orbit of $A$ on inertia to have size two under Frobenius.

| Tower data | $\operatorname{Sw}_F(X\otimes R_i)$ | $W_F(X\otimes R_i)=W_E(A\otimes R_{1,i})$ |
|---|---:|---|
| $r\ne1$ | 24 | $z^{12}\tau(r^2)$ |
| $r=1,\ e\ne i$ | 20 | $z^{10}\tau((e+i)^2)$ |
| $r=1,\ e=i$ | 18 | $z^9$ |

The first row gives all twelve nonbinary leading tower families against both tests. In particular the centered answer is $\tau(c)$ for the coefficient $c=r^2$ of [S6p-tower](S6p-tower.md), independent of $e$ and $i$. In the second and third rows the powers of $z$ refer to the symplectic base lifts in the display. A shift $R_i\mapsto R_i\nu_w$ multiplies each answer by $w$ to the indicated **ground** Swan. The equality of roots on the two fields follows from the induction formula with the unramified quadratic induction constant to the sixteenth power. The exponents of $z$ are half the indicated Swans by [S6-two (1)](S6-two.md).

For centered entries one can remove $z$ entirely. Write $W=W_F(X)$. The last two rows are respectively
$$
 W^2\tau((e+i)^2),\qquad -W^3 .
$$
Indeed $W=W_E(A)$ by induction. At $r=1$ the tower's tame ratio is one by S6p-tower §1, and its standard root is a sign, so $W^2=z^6=z^{10}$. At $e=i$ the chosen tower is the restriction of the symplectic binary lift. Thus $W_E(R_{1,i})=W_F(R_i)W_F(R_i\eta)=-1$, since the unramified quadratic sign $\eta$ acts at exponent three. This gives $W=-z^3$ as required.

## 1. The common sign and tame comparison

Work first in equal characteristic. Put $V=R_{r,e}\otimes R_{1,i}$. Its determinant is one and its form is the tensor product of two alternating forms, hence symmetric. The image is finite. Thus
$$
 W_E(V)=1
$$
by the characteristic-two orthogonal formula of [Deligne (1.4)–(1.5)](https://publications.ias.edu/sites/default/files/Number26.pdf#page=3). This also holds with an invariant line. It remains to compute the tame quotient $r_V(\tau)=W_E(V\tau)/W_E(V)$.

Recall the following consequence of [S6-top §1](S6-top.md). For two representations $V,T$ of pure positive break $b$ whose actions at $b$ are the same scalar, with dimensions $d,m$, one has
$$
 r_V(\tau)^{m^2}=r_T(\tau)^{dm}.                                  \tag{1}
$$
Neither representation has to be irreducible for this identity. Both $\operatorname{End}T$ and $V\otimes T^\vee$ have breaks strictly below $b$. Apply [S6-top (3)](S6-top.md) to $V\otimes\operatorname{End}T=(V\otimes T^\vee)\otimes T$. The tame ratios are multiplicative in $\tau$ by [Deligne–Henniart 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22). In particular their orders divide three on residue twists. For $d=16$ and $m=4$ or $16$ the exponents in (1) are both one modulo three, so the two ratios agree.

## 2. Distinct leading coefficients

Write $v^5=t$, $Y^{16}+Y=v^{-3}$ and $P^{16}+P=v^{-1}$. Over enlarged constants the central character of $R_{r,e}$ is read on the upper groups above $3/5$ from
$$
 r^2Y^5+r e P^5+r e^2 Y^8/v
$$
by [S6-two (3)](S6-two.md), with the three terms of upper indices $3/4,1/4,5/8$, respectively. For $r\ne1$ the leading coefficient on $V$ becomes $r^2+1=r$. It is precisely the leading coefficient of $T=R_{r^2,0}$. Thus $V,T$ are pure at $3/4$ with the same nontrivial scalar. By the tame-ratio calculation of [S6p-tower §1](S6p-tower.md) for $T$, its ratio is $\tau(((r^2)^2)^{-4})=\tau(r^2)$. Formula (1) gives the first row.

## 3. Equal leading coefficients

Suppose $r=1$ but $e\ne i$. The common first term cancels and the character at $5/8$ is read from $aY^8/v$ with $a=(e+i)^2\ne0$. Let $T_0=R_{1,1}\otimes R_{1,0}$. It is pure at $5/8$ with coefficient one. Its ratio on residue twists is one since it descends to $F$. Indeed the trace additive character is Frobenius invariant and $r_{T_0}(\tau)=r_{T_0}(\tau^2)$ forces triviality by multiplicativity.

Consider the constant-preserving automorphism $\sigma$ of $E=k((t))$ sending $t$ to $at$. Take the transported representation $T$ given on the Weil group by precomposition with conjugation by $\sigma^{-1}$, using any extension of the automorphism. This sends the defining equations to their images under $\sigma$. One can take $\sigma(v)=a^2v$, leaving $v^{-3}$ unchanged and sending $Y^8/v$ to $aY^8/v$ up to lower terms. Indeed the image of $Y$ can differ from $Y$ by a translation, whose contribution has at most a simple pole in $v$. Thus the two last characters on $T$ and $V$ agree. The constant-coefficient additive character on $E$ is unchanged by $\sigma$, and reciprocity gives
$$
 r_T(\tau)=r_{T_0}(\tau\circ\sigma)
          =r_{T_0}(\tau)\tau(a)^{10}=\tau(a).
$$
Here $\tau\circ\sigma$ has value $\tau(a)$ on $t$, and ten is the Swan of $T_0$. This proves the second row by (1).

If $r=1$ and $e=i$, write $V=\mathbf1\oplus V_0$ as the endomorphism representation of $R_{1,i}$. The traceless part is pure of break $3/5$ and descends to $F$, so its tame ratio is one by the same Frobenius argument. The invariant line gives one as well. For a nontrivial $\tau$ its conductor-one sum at argument one is
$$
 2^{-1}\sum_{x\in k^\times}\tau(x)^{-1}(-1)^{\operatorname{Tr}_{k/\mathbf F_2}x}=1,
$$
since the trace vanishes at $1$ and equals one at both primitive cube roots in $k$. This gives the last row.

All inputs and products have breaks strictly below one, so these equalities transfer by [Dyadic §4](Dyadic.md). The scaling automorphism was used only in equal characteristic. The labels relative to the matrix coordinates are preserved by [S6p-tower §3](S6p-tower.md).

