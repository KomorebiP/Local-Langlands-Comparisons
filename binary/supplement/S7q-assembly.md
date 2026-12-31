# Completing the binary comparison at Swan one below the rank

30 December 2026 · Research proof for review

## 1. Statement and scope

Let $F$ be any nonarchimedean local field with residue field **exactly** $\mathbf F_2$. Use the smaller partners of [Through-seven](Through-seven.md) over that field, with [Ueda R](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf) and [Ueda Q](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf) as there. For $n=8,10,12,14$ I obtain a proposed bijection between irreducible complex Weil representations of rank $n$ and Swan $n-1$ and supercuspidals of the same rank and Swan. It matches determinant with central character, commutes with unramified twists and preserves the $L$ and epsilon factors of the ordinary pair against every irreducible test of rank $m\le n/2$ and arbitrary conductor. I use geometric reciprocity.

This claim incorporates the **earlier proposed smaller-rank comparison**. In full detail the required smaller inputs are preservation of rank, Swan, determinants and standard roots, comparison on lower tests against the regular level-one line detectors of ranks at most half the test rank, and identification of the level-one leading orbits including multiplicities. The last identification uses the smaller equal-level comparisons or the wild-degree-one prescription, as in [S7-reciprocity §§1,5](S7-reciprocity.md). The argument does not invoke a preassigned correspondence in the target rank. It uses Fourier transforms and the product formula on the arithmetic side.

The equal-characteristic and ramified mixed-characteristic cases are [S7-reciprocity](S7-reciprocity.md) and [S7-transfer](S7-transfer.md) respectively. I give the missing proof for $\mathbf Q_2$ below, without assuming the compatibility of the individual higher-inducing-field calculations in [S7-wild §8](S7-wild.md).

## 2. Transfer of the label and standard root over $\mathbf Q_2$

Fix the prime $2$ and the additive character of conductor ideal $(2)$ whose value on one is $-1$. Any such character suffices. Use the length-one triple with $F_0=\mathbf F_2((t_0))$ and the constant-coefficient sign there. All the rank-$n$ entries in the statement have slope $s=(n-1)/n<1$. Their determinant is unramified by the integral breaks of characters and the binary residue field. Center it at the prime. The entries now have finite image. The length-one equivalence preserves them, their unramified shifts and their standard roots, by [Česnavičius–Imai, Theorem 2.4 and Proposition 2.11](https://arxiv.org/pdf/1504.02546#page=4).

For a centered arithmetic entry $X$ take the corresponding $X_0$. Read its primitive character $H$ of $G_n$ by [S7-fourier §1](S7-fourier.md). The inverse Fourier line has Swan $n-1$, so all characters occur once modulo unramified twists. On the split side over $\mathbf Q_2$, [S7-upper §§1–4](S7-upper.md) constructs the type directly from $H$. Its field prime satisfies $x^n=2A_*(x)$ with the optional correction there. The standard identity
$$
                        W(X)^n=H(A_*)=W(\Pi)^n
$$
follows by the equal-characteristic arithmetic calculation and the mixed-characteristic split calculation [S7-reciprocity §4](S7-reciprocity.md), [S7-transfer §2](S7-transfer.md). Here $A_*(T)=1+\sum_{i=1}^{n/2-1}a_iT^i$ with $(-1)^{a_i}=H(1+T^{n-1-i})$. There is a unique centered lift with $W(\Pi)=W(X)$, since the $n$ possible twists act by the coprime power $z^{n-1}$. This gives a bijection and extends to all unramified translates.

## 3. The lower tests

It is important here that length one alone does not compare a break-one detector. Let $Y$ have positive level $y=w/m<1$ and center it, so that $\det Y=1$. Since $m\le n/2$ one has $y<s$. Write $Y_0$ for its length-one correspondent. The pair and its two factors are below the cutoff. Consequently
$$
 \frac{W(X\otimes Y)}{W(X)^m}
       =\frac{W(X_0\otimes Y_0)}{W(X_0)^m}
       =H_{Y_0}(A_*),                                             \tag{1}
$$
where the last step uses [the absolute Fourier computation](S7-reciprocity.md). The tame case gives one directly.

To evaluate $H_{Y_0}$ let $L_d$ be an unramified induction of a linear detector with regular digit $d$ of degree $f\le\lfloor m/2\rfloor$. Use [S7q-twists (2)](S7q-twists.md) over the unramified field with $a=m_{\rm line}=1$ and virtual difference $Y|_{F_f}-m$. Induction in dimension zero gives
$$
 H_{Y_0}(f_d)=\frac{W(Y_0\otimes L_{d,0})}{W(L_{d,0})^m}
                         =\frac{W(Y\otimes L_d)}{W(L_d)^m},
 \qquad f_d(T)=\prod_{i=0}^{f-1}(1+T/d^{2^i}).
$$
The right-hand quotient is the split value by the smaller comparisons and the standard roots of the detectors. By [S7-reciprocity §3](S7-reciprocity.md), including the mixed-characteristic sign check in [S7-transfer §2](S7-transfer.md), this is the split character of the smaller partner at $f_d$. These $f_d$ generate $G_m$. Thus both characters agree on $A_*$ modulo $T^m$ and (1) gives the required pair factor. This avoids transporting any particular simple type through length one.

## 4. The upper tests

For $y=1$, [S7q-upper §1](S7q-upper.md) gives the quotient $W(X\otimes Y)/W(Y)^n$ as $H$ on the inverse leading polynomial, with multiplicities. This includes every residual test. The lower maps identify this polynomial on the dual split parameter. Over binary residue the leading minus sign makes no change. Thus [S7-upper (1)](S7-upper.md) gives the same quotient. For $y>1$, [S7q-upper §§2–6](S7q-upper.md) proves the arithmetic quotient is one through test rank seven, also the split value. The smaller standard roots restore the unnormalized products.

In particular all five formerly open higher levels in test ranks through four occur in the proof. The two cubic levels $4/3,5/3$ follow by induction of a line from a tame field. The levels $5/4,3/2,7/4$ use the quadratic and quartic cases of the upper argument. The last one can also be proved by the central Brauer argument of [S5-Hc §5](S5-Hc.md) with $s=7/8$. The exceptional endpoint is included without replacing a strict inequality by a weak one.

All pairs have unequal levels by coprimality and the rank bound. The Euler factors are one. The pair Swan is $\max((n-1)m,nw)$ on both sides, by the upper break rule and the unequal-level split conductor formula, and the ordinary conductor adds $nm$. These facts recover the complete epsilon function. Unramified changes on either slot use the same exponent. The change law for additive characters uses the matching determinants. This finishes the proposed comparison.

## 5. Consequences and limits

Using the successive rank-eight drafts [through Swan two](START-EIGHT.md), [three](START-THREE.md), [four](START-FOUR.md), [five](START-FIVE.md), [six](START-TORSION.md) and this note, with the same smaller partners, gives the proposed bounded comparison $C_F(8,7)$ of [Swan-bound](Swan-bound.md). This includes $\mathbf Q_2$. Those earlier layers retain their own proof obligations. The scope of the present rank-eight step is exactly Swan seven, all test conductors.

In arbitrary even rank over $\mathbf Q_2$ the new upper argument covers all level-one tests, all higher tests induced from a line over a field with permutation breaks below one, and all higher tests up to rank seven. The lower comparison has the same conditional range as [S7-reciprocity](S7-reciprocity.md). I have not proved the higher-test result for every larger test rank. Nor do these arguments construct the compatible all-conductor prime-power system over all finite extensions required in Ueda R, Theorem B.
