# Extending the rank range at odd residue primes

Research argument for review · 30 December 2026

Throughout, R and Q are the author's preprints identified in [Through-seven §1](Through-seven.md). This is a proposed extension of the argument of R, conditional on its local machinery.

**Claim.** Let $p$ be odd and put $B=p^{k+1}$ for $k\ge0$. Given the hypotheses PP1–PP3 of [R, Theorem A](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=6) in degrees $1,p,\ldots,p^k$ over the required finite tame extensions, one has the supercuspidal bijections and *all pairs among the degrees*
$$
 \mathcal N_B=\{n:1\le n<2B,\ n\ne B\}.
$$
These agree with Theorem A below $B$ and are uniquely characterized there and in the larger indicated degrees by the center and half-rank comparisons and reciprocity. In particular for $k=0$ this uses only degree one as the supplied correspondence. The claim omits rank $B$, and concerns supercuspidals. I make no segment assertion requiring the omitted rank.

## 1. Auxiliary ranks

For a full parameter on a wild orbit write $d=p^a$ for the wild degree, $E/F$ for the tame stabilizer extension, and $e,f$ for its ramification and residue degrees. The rank is $n=def$. For $n\in\mathcal N_B$ one has $d\le p^k$ since $B\nmid n$. At multiplicity $h$ the full rank divides the actual rank, and $\mathcal N_B$ is closed under divisors.

The new point concerns [R, §18.2](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=108). Use the common extension $K=F_v[w]$ there, of degree prime to $p$, with $w^b=t$, $b$ a common multiple of the tame ramification indices, and $F_v/F$ unramified. Every factor $M$ of $E\otimes_F K$ is unramified of $p$-power degree over $K$. The associated summand has rank $d[M:K]$. Let $o$ be the order of $q=|k_F|$ modulo $e$, with $o=1$ if $e=1$. I obtain
$$
 [M:K]\mid\operatorname{lcm}(f,o)_{p},
$$
where the subscript means the largest $p$-power divisor.

Indeed $E$ is generated over $F_f$ by an $e$-th root of $[a_0]t$, $a_0\in k_f^\times$, by Hensel lifting. The constant extension of degree $L=\operatorname{lcm}(f,o)$ contains all conjugates of $[a_0]$ and the $e$-th roots of unity. Adjoining a root of one of these units is unramified of degree dividing $e$ by the residue-field Kummer calculation and Hensel lifting. Thus the unramified field $F_{Le}$ contains all the required roots of the conjugate units. Since $K$ contains $w^{b/e}$, every such factor embeds over $K$ in $KF_{Le}$. Its degree divides $Le$ and is a power of $p$, proving the assertion. This accounts for roots of unity that can make a factor degree fail to divide $[E:F]$.

Set $H=B/d$, a positive power of $p$ greater than one. We have $ef<2H$. If $H\mid f$, then $B\mid n$, excluded. Also $H\nmid o$. For $e>2$, Euler's totient $\varphi(e)$ is even, divisible by $o$, and strictly smaller than $2H$. Divisibility by the odd integer $H$ would force $\varphi(e)\ge2H$. For $e\le2$ one has $o=1$. Thus
$$
 d[M:K]\le dH/p=p^k.
$$
The same proof works over each ground field separately. The oddness is essential for the totient step. The example in [Through-seven §2](Through-seven.md) explains the extra input at two.

## 2. The other uses of the bound

Follow the proof of R with all ordered pairs in $\mathcal N_B^2$.

* Use the original class calculation through Theorem 14.5, with no enlargement of the supplied set. Theorem 13.3 already classifies the entire locus of the indicated wild degrees, which exhausts $\mathcal N_B$. In §§16–17 and the centered one-copy construction the multiplier $d$ is a supplied power. Retain the full odd-characteristic determinant correction and Weil-index terms of [R, §§18.1, 19–20](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=105). Their graded identities concern the given field lines. The passage to the arithmetic prime-to-$p$ part in Proposition 18.4 tests the two pure ranks $d_i$ only.
* In R, Lemmas 18.5–18.6 and (18.23), every constituent of each upper product is in a supplied rank by §1. The class, center and pair inputs there follow from Theorem 14.5 and PP1–PP3, even if upper ranks agree. Thus the same defect identity (18.23) holds for the enlarged pairs.
* The test in [Lemma 18.14](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=123) has degree at most $n/p<B$, already in the old range. Apply Proposition 18.15's scalar induction as in [Through-seven §3](Through-seven.md) with $p$-primary roots in place of two-primary roots. The common extension degree is prime to $p$ and the detector exponent is prime to $p$. Hence the unique correction works simultaneously on the disjoint full pairs. The tame-origin and unramified changes of Corollary 18.16 use the same detector. In §§18.7 and 21 the full lines in the replacement have ranks dividing the original ranks. The altered line is a tame twist on the same class. The two supplied comparisons of Proposition 21.8 have rank $d$ on both sides. This leaves all multiplicities and common-orbit comparisons within the allowed inputs.
* Theorem 22.1 compares only the original supplied maps. Lower ranks below $B$ have all their old comparisons. Because $\lfloor n/2\rfloor<B$, every generic test needed to identify a dual, twist or transported partner in rank $n$ is available. Use Lemma 15.5, the proof of Proposition 15.6 and the unequal-rank uniqueness argument on p. 174. This gives the asserted identities in both orders without any theorem in rank $B$.

## 3. A concrete all-depth consequence

Take $p=3$, $k=0$. The four degrees $1,2,4,5$ have all mutual supercuspidal comparisons under the claim. Insert [Ueda's cubic construction, main theorem and Proposition 18.2](https://arxiv.org/pdf/2612.08157v4#page=3) in degree three. Pair tests through half rank at degrees four and five require only degrees one and two. At degree three only characters are needed. Thus **$C_F(5,W)$ holds for all $W$ in residue characteristic three** on these local inputs. This insertion does not supply degree three against itself. At $p\ge5$ the same reasoning without the insertion gives every degree below $2p$ except $p$ and all mutual pairs among them. In particular for $p\ge7$ the original Theorem A already suffices through rank five.
