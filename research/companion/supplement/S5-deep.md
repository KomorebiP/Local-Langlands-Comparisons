# Swan five, the deeper matrix tests and a two-test separation

Research calculation for review · 30 December 2026

I use the matrix models of [S5-matrix](S5-matrix.md) over a local field $F$ with residue field $\mathbf F_2$, uniformizer $t$ and additive character $\psi$ of conductor ideal $\mathfrak p_F$. Let $W$ denote the central epsilon value. I work with a centered rank-eight row $\Pi$, with parameter $A$ and inducing character $\Lambda$. The notation here is
$$
 \pi^8=t(1+a\pi+b\pi^2+\pi^7),\qquad A=\pi^{-5},
 \qquad u=\Lambda(1+\pi),\qquad u^4=(-1)^a,
 \qquad a,b\in\{0,1\}.
$$
Only the displayed model and its strict character formula on increments of chain shift at least three are needed below. I treat all irreducible supercuspidal tests $L$ of rank $r\le4$ with Swan $w$ and level $y=w/r>5/8$.

## 1. Results

For the cubic of Swan two, put $w_0^3=t$ and use the binary test labels $v=\beta(1+w_0)=\pm i$ of [S4-four §4](S4-four.md), where $\beta$ is the inducing line of the arithmetic test. Equivalently $v$ is the scalar of the cubic matrix type on this field principal unit for the parameter $w_0^{-2}$. For $y=3/4,1$ let
$$
 R_L=\overline{\operatorname{tr}(D^{-1})/t}
$$
where $D$ is the dual test companion in the powers frame of [Separated](Separated.md), with repetitions. This is defined by the coefficient bound on the linear term divided by the constant term. For a quartic of Swan three, $R_L$ is zero precisely in the inertially self-dual case by [S4-four §3](S4-four.md). At $y=1$ it is the sum of the inverse leading eigenvalues, counted with multiplicities.

I obtain the following quotients.
$$
 \frac{W(\Pi\times L)}{W(L)^8}=
 \begin{cases}
 u^{-1}v^{b-1}(-1)^{b(1+a)},&y=2/3,\\
 (-1)^{a+(a+b)R_L},&y=3/4,\\
 (-1)^{(a+b)R_L},&y=1,\\
 1,&y>1 .
 \end{cases}                                                    \tag{1}
$$
These levels exhaust the possibilities. The Euler factors are one, the pair Swan is $8w$ by the unequal-level rule, and the ordinary conductor is $8r+8w$. The quotient is unchanged by unramified test shifts, and by centered unramified shifts of $\Pi$. I can therefore use unitary lifts.

**Consequence.** The two cubic test values, divided by the respective eighth powers of the standard test roots, distinguish all sixteen inertial models. If $q_+,q_-$ are the values at $v=i,-i$, then $q_+/q_-=(-1)^{1-b}$, $q_+^4=(-1)^a$ and
$$
 u=q_+^{-1} i^{b-1}(-1)^{b(1+a)}.
$$
The standard value on $\Pi$ then separates its eight centered lifts because its shift exponent is five. This is a separation result on the matrix side. The arithmetic computation must obtain these same quotients and must still pass the other tests on the resulting assignment.

## 2. A cancellation on the whole weak group

I use the split integral calculations of [Ueda R, (7.4), (7.9), (7.12)–(7.13), pp. 39–42](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=39) and, where needed, [the repeated version, pp. 125–130](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=125). The use of the two different first polynomials follows the separate evaluations of [Separated §§2–4](Separated.md). I am not applying the statement of R 18.18(iii) across different classes.

Compare $\Pi$ with a centered depth-zero supercuspidal of degree eight, of nilpotent companion $N$ with polynomial $Z^8$. Against a positive-level test this reference gives $W(L)^8$ by scalar replacement. Put the rank-eight row first and $L^\vee$ second. Write
$$
 P_A(Z)=Z^8+\sum_{j=1}^8 c_j Z^{8-j},
 \qquad P_D(Z)=\sum_{i=0}^r d_i Z^i,\quad d_r=1.
$$
At the scalar cut $y$ the graded shallow relations are $Z^8$ and the test's graded relation has nonzero constant coefficient. Thus they are coprime. The bounds are
$$
 v_F(c_j)\ge-\lfloor5j/8\rfloor,\quad
 v_F(d_i/d_0)\ge\lceil iy\rceil,\quad v_F(d_0)=-w .
$$
Use basis weights $-ic$ at a cut $c$ and shifts as in Separated §2. At terminal cut $y$ the difference $\Delta=A-N$ in companion coordinates has last column with entries $-c_j$ in rows $8-j$ indexed from zero. Its shift is at least $-y/2$, since
$$
 (j-1/2)y-\lfloor5j/8\rfloor\ \ge0
 \quad(1\le j\le8).
$$
At $y=2/3$ the consecutive differences here are $1/3,0,2/3,1/3,0,2/3,1/3,0$. At larger $y$ all are positive.

Let $f_A,f_N$ be the two shallow Whittaker functions on the terminal weak group, evaluated on the projected vectors with value one at the identity. For every increment $V$ of shift at least $y/2$,
$$
 f_A(1+V)=\psi(\operatorname{tr}(\Delta V))f_N(1+V).               \tag{2}
$$
Indeed eliminate upper entries as in Separated §3. The lower triangular factor stays weak at every intermediate cut back to $5/8$, since decreasing the cut increases the shift of each strictly lower entry and preserves diagonal shifts. It is strict at $5/8$ since $y>5/8$. The transport (7.4) gives its two strict evaluations with the stated difference. The upper factor contributes identical Whittaker characters. Its increment pairs trivially with the last column of $\Delta$. Products of two weak increments also give trivial phase against $\Delta$ by the positive total shift. This proves (2), including at zeros, even at the three non-strict indices.

In (7.13) the graph $L'$ sends successive shallow basis vectors to the corresponding powers of $D$ on the test cyclic vector. It is unchanged by replacing $A$ with $N$. The extra factor from (2) at $V=xL'$ cancels $\psi(-\operatorname{tr}(L'\Delta x))$ pointwise for every rectangular variable $x$. This keeps the whole reverse integral, including its nontrivial weak digits. The volumes, central sign and conductor powers agree. The changes still to be evaluated are
$$
 T=P_D(A)/d_0, \qquad C=P_A(D)D^{-8}=1+\sum_j c_jD^{-j},
 \qquad \psi(r c_1).
$$
The first translation is read inversely on the shallow row. The second is inverted in the denominator on the dual test, hence contributes its direct dual action to the quotient when scalar. The last factor is the monic-frame phase, a sign since $c_1$ is integral. In the forward translation $d_0$ acts trivially by the center. At each cut from $5/8$ to $y$ the polynomial after division by $d_0$ is a norm unit since the initial relation at $y$ is nilpotent and the other terms have strictly positive shift earlier. It commutes with the relevant companion and preserves each strict character by cyclicity of trace, so the translation commutes with the projectors and can act before projection by (7.4). For the nilpotent reference the same holds all the way back to a sufficiently small positive cut, where the increment has shift greater than that cut and gives the identity. In particular one does not need the reference translation to be strict already at $5/8$.

## 3. Levels at least three quarters

At these levels $C-1$ has shift strictly above $y/2$ and acts by the strict formula. It can be moved through the weak test group preserving this scalar, by the shift bound. Terms of degree at least two in the inverse have shift above $y$. The reverse contribution is therefore the sign of
$$
 \sum_j c_j\operatorname{tr}(D^{1-j}).
$$
The $j=1$ term cancels the monic frame. Among $j\ge2$ the only possible failures of $(j-1)y>\lfloor5j/8\rfloor$ are $j=2$ for $y=3/4,1$ and $j=5$ for $y=3/4$. The last gives no sign, since $D^{-4}/t^3$ acts on quartic grades by a scalar with multiplicity four. The index-two contribution is the residue of $tc_2$ times $R_L$.

For completeness, $\overline{tc_2}=a+b$ in $\mathbf F_2$. Write $s_m=\operatorname{tr}(\pi^{-m})$. The polynomial of $\pi^{-1}$ is $Z^8+aZ^7+bZ^6+Z-t^{-1}$. The sums through $s_7$ are integral. The coefficients of $t^{-1}$ in $s_8,s_9,s_{10}$ are $8,-9a,10(a^2-b)$ by Newton's formulas. Thus $c_2=(s_5^2-s_{10})/2$ has $t^{-1}$ coefficient $5(b-a^2)$. This is an integral symmetric-polynomial calculation before specialization, so division by two is not performed in the local field. Also $\overline{c_1}=\overline{-s_5}=a$.

For the forward character the terms of $T-1$ have shifts at least $\lceil iy\rceil-5i/8$. For $1\le i\le4$ these exceed $5/16$. They exceed $5/8$ except possibly at $i=1$ for $y=3/4,1$ and $i=4$ for $y=3/4$. Thus the strict trace formula applies. At index one the contribution vanishes by integrality of $\operatorname{tr}(A^2)=c_1^2-2c_2$ and $v_F(d_1/d_0)\ge1$. At index four, $d_4=1$, $v_F(d_0)=-3$, and
$$
 t^3 A^5=\pi^{-1}(1+a\pi+b\pi^2+\pi^7)^{-3}.
$$
The residue of its trace is $a$, since the constant has multiplicity eight and positive powers of $\pi$ have trace divisible by $t$. This proves the last three rows of (1).

## 4. Cubic level two thirds

Here $D=-w_0^{-2}$ and $P_D(Z)=Z^3+t^{-2}$. The dual principal-unit character of the test field is $\beta^{-1}$ by [S4-four §4](S4-four.md). On the cubic weak group the field principal units act by scalars on the inducing space and the weak group preserves that space. Thus $C^{-1}$ can be read there without dropping a weak digit.

On the shallow side the forward translation is
$$
 T=1+t^2 A^3
 =1+\pi(1+a\pi+b\pi^2+\pi^7)^{-2}.
$$
Modulo $\pi^6$ we have $T/(1+\pi)=1+a\pi^3+a\pi^4+b\pi^5$, since the residue characteristic is two and $v_K(2)\ge8$ in mixed characteristic for $K=F(\pi)$. This quotient lies in the strict group. The trace of $a\pi^{-2}+a\pi^{-1}+b$ has residue zero by $s_2=a^2-2b$ and $s_1=-a$. The forward factor is therefore $u^{-1}$.

On the test side,
$$
 C=N_{K/F}(1+w_0^2\pi^{-5})
 \equiv 1+(1-b)w_0+(a+b+ab)w_0^2\bmod w_0^3.                  \tag{3}
$$
Here the norm means the norm polynomial evaluated after scalar extension by $w_0$. To verify (3) let $V^5=w_0$. Evaluate the resultant of $X^8-t(1+aX+bX^2+X^7)$ and $X^5+w_0^2$ by substituting the five roots $X=-\mu V^2$ of the latter. Divide by $N_{K/F}(\pi)^5=(-t)^5$. Relabeling the fifth roots of unity by $\mu\mapsto\mu^3$ gives the product of the five evaluations of
$$
 1-V-aV^2+bV^4-V^{14}.
$$
The product has only multiples of five as powers of $V$. Up to degree ten the last term is immaterial, and all coefficients can now be reduced modulo two since $w_0^3=t$. For an explicit enumeration, take $I=\{0,1\}\cup\{2:a=1\}\cup\{4:b=1\}$. In the determinant of multiplication by $1+V+aV^2+bV^4$ in the five powers basis, retain permutations $\sigma$ with all offsets $(\sigma(i)-i)\bmod5$ in $I$. The exponent of $w_0$ is the sum of the offsets divided by five. The numbers of terms for exponents one and two, before reduction, are
$$
\begin{array}{c|rrrr}
 (a,b)&(0,0)&(1,0)&(0,1)&(1,1)\\ \hline
 1&1&11&6&16\\
 2&0&1&5&21
\end{array}
$$
which proves (3). Since $\beta(1+w_0^2)=-1$, the reverse contribution is $v^{b-1}(-1)^{a+b+ab}$. Multiplying by the frame sign $(-1)^a$ and the forward factor gives the first row of (1).

The argument uses no comparison in rank eight. Its dependence on the local split computations, especially the transport and support at the non-strict cut, is the same as in S4-four §4. [The finite checks](S5d_checks.py) verify the shifts, determinant enumeration and injectivity of the two cubic values. They do not verify the functional identities themselves.
