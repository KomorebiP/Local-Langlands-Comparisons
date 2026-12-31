# A simultaneous assignment and the exact remaining quartic comparison

30 December 2026 · Research argument for review

I use the conventions of [Binary-five §1](Binary-five.md), the 98 inertial families of [START-SIX](START-SIX.md), and the ordinary quartic test order $(R_0,R_1,C_+,C_-)$. The central variable $W$ is the root at $1/2$ for the chosen additive character of conductor ideal $\mathfrak p$. Centering fixes the determinant or center at $t$ to be one, and $I=W^4$. Let $m$ be test rank, $1\le m\le4$, and $y$ the Swan conductor divided by $m$.

## 1. What the comparison establishes

Subject to the lower-rank inputs and the calculations linked below, I obtain a bijection at rank eight and Swan six over either characteristic with residue field of order two, commuting with unramified twists, preserving determinants as central characters, the standard factor and all pair conductors against irreducible tests through rank four. It also preserves the full local factors for **every one of those tests with $y\ne3/4$**. In particular all tests through rank three are covered. For $y=3/4$ only the four rank-four Swan-three families remain. No phase identities for them are needed for this partial statement.

For unequal levels the ordinary conductor and normalized phase are determined as follows. The pair Euler factors are one by irreducibility and the unequal ranks. A positive upper group above the smaller level sees the pure action of the larger one, so the pair Swan is $8m\max(y,3/4)$, to which $8m$ is added for the ordinary conductor. The split conductors were computed in the preceding stage. For a centered large entry $X$ write $Y$ for a test on either side, using ordinary tensors or pairs as appropriate.

* For $y<3/4$ divide $W(X\times Y)$ by $W(X)^m\det Y(t^6)$, reading the central character on the matrix side. The quotient is $(-1)^\alpha$ for the quadratic $D$ of Swan one and the three quartics $B_j$ of Swan two. It is $q_v$ on the cubic of Swan two labeled $v=\pm i$. Otherwise it is one.
* For $y>3/4$ divide by $W(Y)^8$. Above one the quotient is one. At one take $R,E_2,P_3$ to be the sum, second elementary sum and third power sum of the inverse leading digits with multiplicity, as in [S6p-upper-matrix §1](S6p-upper-matrix.md). The quotient is
$$
 U_1^{R}(-1)^{B E_2+C(P_3+R)},                                      \tag{1}
$$
where $U_1$ is its value on a line of break one, and $B,C$ here are bits.

The [phase table](swan-six-unequal.csv) records everything needed in these rules. In each column ending in _24 the integer $j$ denotes $\exp(2\pi i j/24)$. In particular $q_i,q_{-i},U_1$ are recorded in the two cubic columns and the line column. The determinant and conductor transformation laws restore unramified translations. For other additive characters the change law is the same on both sides.

### 1.1. Torsion one

Take the 28 arithmetic entries of [S6-wild](S6-wild.md) and the types of [S6-models](S6-models.md). At index $r=1$ use the unique family with the indicated ordered minimum, remembering to take the dual in computing matrix distance. At $r=3,5$ use the bits of [S6p-lower-one](S6p-lower-one.md), repeated here with the choice of upper factors. Use $j,l$ for the octic line exponents, so $\lambda(1+u)=\zeta_8^j$ and $\lambda(1+u^3)=(-1)^l$ at $g=1$, and $\lambda(1+u)=i^j$ at $g=3$.

| Source | $r$ | $a$ | $b$ | $c$ | $U_1$ |
|---|---:|---:|---:|---:|---|
| $R_e D$ | 1 | 0 | 0 | 0 | $1$ |
| Quartic with $D(u)$ or $D(u)\chi$ | 1 | 1 | 0 | 0 | $-1$ |
| Quartic with $I$ | 3 | 1 | 1 | 0 | $1$ |
| Quartic with $J$ | 3 | 1 | 0 | 0 | $-1$ |
| Octic $g=3$ | 3 | 0 | $j\bmod2$ | 0 | $(-1)^j$ |
| Octic $g=1$ | 5 | 0 | $j\bmod2$ | $l+b$ | $I^2(-1)^{jl}$ |

Use $B=b$ for $r=5$, otherwise zero, and $C=0$. At $r=5$ choose the extension with the given $I$. This exists uniquely because the four values at fixed bits are precisely the fourth roots of $(-1)^b$ by [S6-one-standard](S6-one-standard.md). At $r=3$ match the two remaining families for each $(a,b)$ in any order at this stage. Their common $I$ is $-1$ when $a=0$ or $b=1$, and $1$ otherwise. The same table gives the lower signs of [S6p-lower-matrix §1](S6p-lower-matrix.md) by S6p-lower-one. The upper signs follow from [S6p-upper-one](S6p-upper-one.md), including [the residual calculation](S6p-residual.md), and agree with S6p-upper-matrix (2) since $b(1+c)=jl\bmod 2$ at $r=5$.

**Reconciling mixed-characteristic labels.** The lower calculation transfers the completed comparisons with levels below one. The upper calculation evaluates tests in the actual field. Here is why they give one assignment.

* The tensor entries and quartic block systems transfer with the underlying representations. The rank-two residual determinant distinction in the quartic block is preserved as in S6p-upper-one §4. Interchanging the two choices of inducing scalar only twists the residual by a quadratic line and leaves its determinant unchanged. The two nearest-$C$ rows have identical unequal-level quotients.
* The two octic blocks are intrinsic by their different last projective jumps as in S6p-upper-one §3.1. At that jump all eight wild weights are distinct by the last nonzero translate calculation of S6-wild §4. Thus their lines and stabilizers transfer, including the order of a weight character on the wild inertia of its stabilizer. For $g=3$ this order is four exactly when $j$ is odd, by the unit group modulo depth four. This is the only part of $j$ used on either side.
* At $g=1$ both labels give $I=\zeta_8^{3j}$ by S6p-upper-one §3.1 and S6-one-standard §1, so $j$ is unchanged. For even $j$ take $l$ from the transferred lower calculation. The upper quotient is independent of $l$. For odd $j$ take $l$ from the actual inducing line used for the upper calculation. The lower quotient is independent of $l$. In each case both signs occur once for that $j$. This is the meaning of the last bit of the first-octic coordinate in the table over a mixed-characteristic field. No assumption about transportation of a spare first-octic digit is required.

The cubic labels in the lower calculation are those of the induced lines on $w^3=t$ with $\beta(w)=-1$ and $\beta(1+w)=v$. They are retained by the length-one comparison. Indeed the permutation is tame with unramified sign. Its induction constant is unchanged by the tame comparison. The line root at argument $w^{-2}$ is $\beta(w)^2(1+v^{-1})/\sqrt2$ by averaging on the second digit. The determinant fixes $\beta(w)$ up to a cube root, and the two values of $(1+v^{-1})/\sqrt2$ differ by a primitive fourth root. Thus the root and determinant recover the label.

### 1.2. Torsion two

Use [S6p-upper-two §§1–2](S6p-upper-two.md) for the assignment, including the prescribed residue action and the rule for repeated classes. In the notation there let $\operatorname{Tr}$ denote absolute trace on $k=\mathbf F_4$. The quartic digits of the inducing parameter over the unramified quadratic are explicit. For a monomial $K_j,\beta$ with top coefficient $h$ they are
$$
 a=j,\quad c=h/j,\quad \ell(z)=\beta(1+[z]u_j).
$$
For a tower $R_{r,e}$ they are
$$
 a=0,\quad c=r^2,\quad \ell(z)=(-1)^{\operatorname{Tr}(r^2e z)} .
$$
These follow from S6p-upper-two §6 and [S6p-tower](S6p-tower.md), which also supplies the transfer argument. Residue twists are as in [S6-two §7](S6-two.md). The lower formulas are [S6p-lower-two](S6p-lower-two.md), including the proof of the tame cubic step by rank-one and rank-two tests. They are exactly S6p-lower-matrix (1). For the upper factors use S6p-upper-two §§3–5 and S6p-upper-one §1. They give S6p-upper-matrix (4), hence (1) here with
$$
 U_1=\ell(c)^{-1}(-1)^{\operatorname{Tr}(a+c)},\qquad
 B=\operatorname{Tr}(a),\qquad C=\operatorname{Tr}(c).
$$

For both torsion numbers the matched families have the same value of $I$. As in START-SIX choose one pair of centered lifts with equal $W$ and extend equivariantly by unramified twists. The unramified stabilizers agree. This completes the proposed partial bijection.

## 2. Three probes are sufficient and necessary for the 82 groups

Start with the torsion number, ordered conductor vector and $I$. These partition the families into 32 groups. Adding every unequal-level factor up to rank four gives 82 groups. The result is attained by adding just the break-one line, $D$ and the cubic $L(i)$. The ranks are respectively one, two and three. The minimality concerns **individual irreducible tests**, conditional on the starting data, with choices fixed across the table.

For a finite proof project the table onto the starting data and selected columns. There are at most eleven relevant columns, the three lower quotients and the eight values of (1) on the whole binary cube. Allowing all eight only enlarges the possibilities. The [enumeration](s6p_checks.py) gives respective maxima 60 and 76 for one and two columns, attained by the line and then the line with the cubic. The three indicated actual tests attain 82 and the complete table has 82. Quotients multiplicatively determined by the starting data give no further columns. This proves minimality. At fixed $W$ the same conclusion applies to the four replicated groups of roots at each $I$.

There are 20 singletons and four pairs at torsion one. The pairs have index three, two pairs from the second octic and one each from the two quartic determinant types. There are 52 singletons and six triples at torsion two. Each triple varies the residue character on a nonfixed class with $c=1$. In particular all sixteen first octics and all 48 torsion-two families of constant pair Swan 24 now have individual labels. A singleton here still requires every equal-level root to be verified.

## 3. Removing the choices of centered lifts from the remaining problem

Write $s_j$ for the four recorded pair Swan exponents and $P_j$ for the four unknown pair roots, with the four tests fixed once on both sides. Under the centered twist $z\in\mu_8$ these roots change by $z^{s_j}$ while $W$ changes by $z^6$. The effect of changing test lifts is the same on the two sides. The following four quantities are independent of the choice of large centered lift.

* At torsion two all $s_j$ are even. Take $P_j/W^{k_j}$ where $0\le k_j<4$ solves $6k_j\equiv s_j\bmod8$.
* At torsion one let $p$ be the first odd $s_p$. Take $P_p^2/W^{k_p}$ with $6k_p\equiv2s_p\bmod8$. For $j\ne p$ take $P_j/(P_p^{\epsilon_j} W^{k_j})$ with $\epsilon_j=s_j\bmod2$ and $6k_j\equiv s_j-\epsilon_j s_p\bmod8$. Again take $0\le k_j<4$.

**Criterion.** A completion preserving the tests in question exists exactly when, in each of the 82 groups, the multiset of these four-tuples agrees on the two sides. This allows any required permutation inside a tied group. For a specific preassigned family matching the comparison must instead hold pairwise.

Necessity follows from invariance. For sufficiency, pair equal tuples in each group. Choose centered lifts with the same $W$. The four roots agree immediately at torsion two. At torsion one the odd pivot agrees up to sign. The two possible lifts over $W$ differ by the centered twist with value $-1$, since the kernel of the sixth power on $\mu_8$ is $\{\pm1\}$. This changes the pivot sign. After choosing it, the other three identities follow from the ratios. Extend by twists. This proves the criterion, including both directions, independently of how the quartic identities are eventually calculated.

For example all sixteen first octics have $s_j=23$. In their ordinary test order the four comparisons are
$$
 \frac{P_{R_0}^2}{W},\qquad
 \frac{P_{R_1}}{P_{R_0}},\qquad
 \frac{P_{C_+}}{P_{R_0}},\qquad
 \frac{P_{C_-}}{P_{R_0}} .
$$
On the 48 all-24 families the four $P_j$ themselves are lift independent. The [target list](swan-six-targets.csv) specifies all 392 expressions by their exponents. The file contains **no evaluated equal-level roots**. The criterion gives the remaining work for this rank and Swan only.
