# Two digits suffice away from the unramified dyadic field

30 December 2026 · Mixed-characteristic extension for review

I extend [the even-rank comparison](S7-reciprocity.md) to a characteristic-zero local field $F$ with residue field $\mathbf F_2$ and $v_F(2)\ge2$. I keep exactly the same hypotheses on the **smaller partners over $F$**, including preservation of standard roots. I take the same rank $n=2b$ and Swan $n-1$. In particular for $b\le7$ I use [Through-seven](Through-seven.md). This argument needs no transport of a split type or of a higher-conductor test across fields.

## 1. A common quotient at length two

Write $F_0=\mathbf F_2((t_0))$ and choose a prime $t$ of $F$. Use the isomorphism of length-two triples carrying $t_0$ to $t$ in the module of primes modulo their third power. This is possible because $2=0$ in $O_F/\mathfrak p_F^2$, and $\mathfrak p_F/\mathfrak p_F^3$ is free of rank one over this ring. Choose the constant-coefficient additive sign over $F_0$ and a corresponding additive character over $F$ of conductor ideal $\mathfrak p_F$. The comparison on $\mathfrak p^{-1}/\mathfrak p$ means taking the residue sign on the constant digit and the value one on the inverse prime.

I use [Deligne's equivalence in Česnavičius–Imai, Theorem 2.4, §§2.6–2.10 and Proposition 2.11](https://arxiv.org/pdf/1504.02546#page=4). The Weil quotient by the upper group at two, its ramification filtration, and local constants for corresponding representations and additive characters match. Thus all representations with every break **strictly less than two** are available. Tensor products, determinants, irreducibility and unramified shifts are preserved, as are restrictions and inductions along corresponding unramified extensions. This suffices for the standard and pair calculations below. Ground determinant-one normalizations at levels below one remain unchanged.

I detail what happens at level one. On an unramified extension use the induced triple and trace character. The comparison of the two required additive digits is unchanged after trace by the trace on the free unramified residue algebra modulo the square of the prime. For any corresponding lines of break one, the characters on principal units of depth one match. Indeed multiply both additive characters by corresponding units $1+t a$ and $1+t_0 a_0$ and apply the same epsilon comparison again. These scaled additive characters still correspond, because their values on the comparison quotient depend only on the units modulo the square of the prime. The transformation rule for epsilon factors recovers the matching multiplicative values on these units. The same argument applies on all residue units. In particular the inverse-digit orbits of the linear detectors agree. Any ambiguity in their prime values is unramified and immaterial in the normalized quotient (2) of [S7-reciprocity](S7-reciprocity.md) by the unequal pair Swan.

For a general irreducible test of level one, the last-group eigenspaces and their multiplicities on the equal-characteristic side are the linear sectors in [S7-reciprocity §5](S7-reciprocity.md). After unramified extension these are recognized by the line twists which lower the break on the corresponding pieces. The equivalence preserves these decompositions and the line digits, so it gives the same leading orbit on the mixed-characteristic side. Equivalently pair with the regular unramified line detector and track the drop in Swan. This gives the orbit used by the smaller maps over $F$.

## 2. The assignment and the three ranges of tests

Transport each centered $X$ from the equal-characteristic Fourier construction by the length-two quotient. All large rows are available this way, since their break is $(n-1)/n$. The determinant and $W$ match. Assign the split label $H$ from [S7-upper](S7-upper.md) over $F$ and select the centered lift by $W$.

Here are the mixed-characteristic details on the split side. The standard-root proof [S7-reciprocity §4](S7-reciprocity.md) works verbatim with $\psi$ on the residue field and even $n$. In the lower calculation [§3](S7-reciprocity.md) use $-B$ for the dual in the second slot. The forward normalized polynomial now evaluates with $-tD$ in place of $tD$. These changes have an extra digit in every affected term because $v_F(2)\ge1$, and hence shift above $y$. In the reverse traces the signs $(-1)^{1-j}$ disappear on reduction, as all the terms after cancellation are integral. The central character on units is trivial. The upper formula for $Y$ against the detector uses the ordinary $Y$ in the first slot and the inverse leading orbit in the dual second slot, unchanged on the residue field. Thus (3) and the split proof of (1) remain valid. These split observations actually require only binary residue.

* For $y<1$ take the corresponding arithmetic test over $F_0$. Its determinant is still one after centering. The arithmetic quotient is unchanged by transfer. For tame tests it is one. Otherwise the absolute formula [S7-reciprocity §§1–2](S7-reciprocity.md) writes it as $H_Y(A_*)$. This character is determined by normalized pairs of that test with level-one detectors of degree at most $\lfloor m/2\rfloor$. All those pairs also transfer at length two. Over $F$ the smaller partners therefore identify the arithmetic and split $H_Y$, which proves the comparison. There is no need to identify the spare labels of any inducing field under transfer.
* For $1\le y<2$ the arithmetic quotient $W(X\otimes Y)/W(Y)^n$ transfers directly. It is one above level one, and at level one it is $H$ on the inverse-digit polynomial by [S7-fourier (6)](S7-fourier.md). The digit check in §1 and [S7-upper (1)](S7-upper.md) give the split value.
* For $y\ge2$ we have $y>2(n-1)/n$. Apply [Deligne–Henniart 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) to the virtual difference $X-n$ against $Y$. Its determinant is one, so the quotient is one as on the split side. No transfer of $Y$ is used in this range.

Standard roots of all smaller partners undo the normalizations. The conductors and Euler factors follow as in [S7-reciprocity §5](S7-reciprocity.md). This proves the proposed comparison under the stated smaller-rank inputs.

## 3. The remaining field

Among characteristic-zero local fields with binary residue, $v_F(2)=1$ forces $F=\mathbf Q_2$. There the length-two rings have different characteristics. The length-one equivalence still transfers the entire comparison of arithmetic rows **below** level one, but need not identify a digit distinguished only by a level-one probe. This is why [S7-octic](S7-octic.md), [S7-lines](S7-lines.md) and [S7-wild §8](S7-wild.md) make additional direct calculations.

In rank eight, taking those calculations as proposed, the standard, all lower tests and seven regular level-one probes match on $\mathbf Q_2$. Strict twisting covers $y>7/4$. Besides the other level-one tests the only positive test levels still requiring a general comparison are
$$
                   5/4,\quad 4/3,\quad 3/2,\quad 5/3,\quad 7/4.
$$
This list comes from ranks at most four, including the endpoint where the strict inequality fails. One may try to reduce these over the explicit inducing fields by moving the higher test past a character or a rank-two inducing parameter. The length-two proof here gives no such implication at $v_F(2)=1$.
