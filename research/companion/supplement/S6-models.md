# Explicit split representatives at Swan six and torsion one

30 December 2026 · Second calculation for review

I give a direct count by simple characters of the three critical indices in [S6-top-matrix §4](S6-top-matrix.md). This also supplies small parameters for future phase calculations. Use the conventions and recursive simple-type inputs of [S4-types §2](S4-types.md) and [Ueda R, Local input 16.1](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=87). Write $[i,S]e_j=\mathbf1_{j\bmod8\in S}e_{j+i}$ on a complete chain with $e_{j+8}=t e_j$. Write $\delta$ for the full shift by one. A mask has two sums, over even and over odd sources in $\mathbf F_2$. I write $U^j=1+\mathfrak P^j$.

## 1. Parameters and choices

Put $\gamma_a=\delta^{-6}+a[-4,\{0,1\}]$ for $a=0,1$. Its action is the same on the even and the odd chains, each of period four. There it has degree four by the invertible initial symbol of degree $-3$ in period four, and minimal index three. The two values of $a$ give the two second digits of S6-top-matrix §2. Let $M$ be the centralizer of $\gamma_a$, the two-by-two matrix algebra over the quartic. Its radical filtration on the staggered chain has symbols constant on each parity class in every shift. Indeed commutation with $\delta^{-6}$ forces this condition, and each parity map lifts by a quartic field multiplier between the two suitably translated chains.

Take these parameters $\beta$ with all displayed bits independent.
$$
\begin{array}{c|c|c|c|c}
 r &\beta & \text{parameters} & \text{characters per parameter used} &\text{total}\\ \hline
 1&\gamma_a+[-1,\{0,1\}]&2&2&4\\
 3&\gamma_a+[-3,\{0,1\}]+b[-2,\{0\}]&4&2&8\\
 5&\gamma_0+[-5,\{0,1\}]+b[-4,\{0\}]+c[-3,\{0\}]&4&4&16
\end{array}
$$
In each row write $\gamma$ for the displayed quartic. Let $P$ be its degree-four minimal polynomial. In $P(\beta)-P(\gamma)$ the first nonzero symbol is the full shift by $-18-r$. Indeed the four placements of the term of shift $-r$ among the three shifts $-6$ translate its mask by $0,2,4,6$ and sum to the full mask. Terms with more perturbations have higher shift. Lower terms of $P$ that can involve a perturbation have strictly higher shift by the coefficient bounds and coprimality of three and four. This odd shift generates all eight grades, so the powers argument of S4-types proves that $K=F[\beta]$ is a totally ramified octic with the given ideal chain.

If $X$ has nonnegative shift and $[\beta,X]$ has shift at least $1-r$, then $[P(\beta),X]$ has shift at least $1-r-18$. The degree-zero action of $X$ must therefore be constant. The bound fails one earlier by projection onto the even copy. This proves the critical index $r$ by the commutator criterion and gives the approximation $\gamma$.

Put $s=(r+1)/2$. At $H^s(\beta)=H^s(\gamma)$ use a transferred quartic simple character multiplied by the trace character of $\beta-\gamma$. For $r=1$ use the two different quartic simple characters at the fixed $a$. For $r=3,5$ fix one quartic character for each $a$, the same one throughout that row at that $a$. By the simple character recursion,
$$
 H^1(\beta)=U_K^1 H^s(\gamma),\qquad
 H^j(\gamma)=(U^j\cap M)U^4\quad(1\le j\le3).
$$
Here $K^\times$ acts by chain translations. The extensions over the field principal units in the recursion differ by arbitrary characters of $U_K^1/U_K^s$ of order as a group $2^{s-1}$. Indeed the restriction on the intersection $U_K^s$ is prescribed, and the full-parameter centralizer is $K$ itself. This gives the two and four choices in the last two rows. The residue datum is trivial. The full-degree types give supercuspidals of level $6/8$ and torsion one.

## 2. Testing conjugacy

Different $r$ have different approximation distances. At $r=1$ the four distinct quartic predecessor characters give four different nearest quartic endo-classes at distance $1/8$, so all four constructions are distinguished. For $r=3$ different $a$ also have different pairs of nearest classes since $3/8<1/2$. I check the remaining distinctions by conjugacy on the common chain, using the complete simple character criterion of S6-top-matrix §1. Any translation in the normalizer can be removed with a prime of one of the full parameter fields normalizing the corresponding simple character, so the conjugator can be taken in $U^1$.

For the rest of this argument fix $r=3$ or $5$, the predecessor $\gamma$ and the same predecessor character. Let $g$ be such a conjugator between primed and unprimed choices. Put $D=g\beta-\beta' g$. Equality on $U^4$ forces $D$ to have shift at least $-3$. Equality on $H^3$ further forces both parity sums of its degree $-3$ symbol to vanish. To see this, a test increment of degree three with parity-constant symbol may be lifted in $M$. It is carried by $g$ to itself modulo $\mathfrak P^4$. Evaluate the two original characters on this common increment using the common predecessor, then evaluate the difference of the conjugated increment by the strict character on $U^4$. Cross products with that difference have shift at least seven. This gives exactly the trace pairing with the degree $-3$ difference of parameters after conjugation, the same symbol as $D$ up to sign. The two independent parity-constant symbols read the two sums. This argument avoids treating every weak increment as a strict one.

### Critical index five

The degree $-5$ equality forces the shift-one symbol of $g-1$ to be a pair $(x,y)$ of parity constants. At degree $-4$ the shift-two commutator with $\delta^{-6}$ has zero parity sums. The commutator of that shift-one symbol with $[-5,\{0,1\}]$ has parity sums $(x+y,x+y)$. Thus
$$
 (b+b',0)=(x+y,x+y).
$$
It follows that $b=b'$ and $x=y$. Remove the shift-one symbol by a field principal unit on one side. This preserves the character, and the field prime has full shift-one symbol since the residue field is binary. Now $g-1$ starts in shift two. The degree $-4$ equation forces its new shift-two symbol to be parity-constant, say $(x',y')$. The degree $-3$ parity test now reads
$$
 (c+c',0)=(x'+y',x'+y').
$$
Indeed the degree-three part of $g-1$ only gives a cyclic difference with $\delta^{-6}$. Thus $c=c'$ and another field unit removes shift two. The remaining $g$ lies in $U^3=J^3(\beta)$, which fixes the entire simple character by the Heisenberg group rule. Hence all four choices of extension for each parameter are distinct.

### Critical index three

Here the degree $-5$ equation again gives parity constants $(x,y)$ in shift one. The degree $-4$ equation forces parity constants in shift two. Thus $g$ lies in $(U^1\cap M) U^3$ by lifting these symbols in succession. The common predecessor character on $H^2(\gamma)$ is fixed by this group, since the field centralizer units act by the determinant rule and $U^3\subset J^1(\gamma)$.

Compare on $H^2(\gamma)$ by removing this common predecessor character. In the remainder only the trace of the perturbation acts. The discrepancy on degree two comes from the degree $-2$ difference of perturbations and the shift-one commutator with $[-3,\{0,1\}]$. As before the two parity sums give $(b+b',0)=(x+y,x+y)$. Remove the common shift-one symbol by a field unit. The remaining conjugator, whose shift-two symbol is parity-constant, belongs to $(U^2\cap M)U^3=J^2(\beta)$. Thus $b=b'$ and equality also holds on the full simple character. This distinguishes the two extensions at each parameter.

These distinctions give $4+8+16=28$ families, the full torsion-one count. The conductors now follow from the distances in S6-top-matrix §4. These are candidates for computing the pair roots. Conjugacy of the truncated data by itself would not compare those roots.
