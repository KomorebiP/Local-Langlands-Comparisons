# Rank eight at Swan four

30 December 2026 · Working paper for independent review

[Read the main argument](Binary-four.md) · [Open the 208 centered entries](swan-four.csv) · [Previous checkpoint](START-THREE.md)

I obtain a proposed local construction for the next layer of complex $\mathrm{GL}_8$ over fields with exactly two residue elements. It includes $\mathbf Q_2$ and $\mathbf F_2((t))$. There are **73 new families and 208 centered entries**. The claim compares the full factors with every irreducible test in ranks one through four, including arbitrarily deep tests. It relies on existing local inputs and the arguments in the linked notes. It has not been independently refereed.

## The mathematical change

At Swan three none of the smaller tests had the same depth as the rank-eight input. At Swan four both rank two and rank four can have depth $1/2$. The leading wild actions sometimes cancel. This produces nine conductor patterns, with the largest still leaving 45 different families indistinguishable. Matching the actual local constants requires more information.

* For the 54 families with four self-twists I use the finite residue character and the standard value, then compare against lower-rank entries over the unramified quartic. [Read the factor calculations](S4-four.md).
* With two self-twists the twelve nonrepeated families require a choice of sign which is invisible to the standard comparison alone. I choose it by a pair exponent of six or fourteen, after fixing the standard value in a real model. [See the conductor calculation and repeated case](S4-two.md), [the other depths](S4-interior.md) and [the equal-depth proof](S4-contact.md).
* The six families with only the identity self-twist require three different constructions. [See the matching argument](S4-assembly.md), [the field calculations](S4-wild.md) and [the matrix calculations](S4-types.md).

The proposed rank-eight conclusion together with the earlier lower-rank work gives $C_F(8,4)$. The [prior result for all powers of two](Binary-three.md) remains at Swan bound three. The goal of an independent local construction in all ranks still requires control at unbounded conductors and over the extensions in Ueda's reduction. The separate [Paper XI requirements](Packet.md) remain separate obligations.

## Reading the table

The CSV is an index of the proposed assignments, conductor exponents and selected phases. It does not store a numerical value for every test. The formulas and the sign-selection rules are part of the construction.

* The four columns starting with “sw” give pair Swan conductors for the tests in the main argument. Add the product of the ranks to get the ordinary conductor. The $B_i$ column applies separately to all three labels.
* Every shift $m$ means a further unramified twist by $\exp(2\pi i m/8)$ at $t$. The shifts run from zero to $8/b-1$ for torsion number $b$. The column W120 gives the exponent of $\exp(2\pi i/120)$ in the centered standard value. “full” in the scope column records that the proof covers every lower test in the stated range. It is not a numerical certification label.
* For torsion one the labels J and Q use the chosen representatives of S4-assembly. In M$j$ put $r=i^j$ and first center by the prime value $\exp(2\pi i j/32)$.
* For the other labels let $g$ satisfy $g^4+g+1=0$, and put $c=g^5$. A label II.$i.l.j$ or III.$i.l.j$ has pair $\{g^i,g^l\}$ and twist $\tau(c)=\exp(2\pi i j/3)$. Use the raw representative of S4-contact and initially center by prime value one for split pairs and $\exp(2\pi i/16)$ for nonsplit pairs. For I use the centered repeated entry of S4-two.
* For F$f.i.j$ in torsion four put $a=g^i$ and $\xi(g)=\exp(2\pi i j/15)$. Start with $b=\xi^8(a)$ in S4-four. The extra phase columns on these rows give the low cubic sign, two binary norm digits, the sign when $R_L=1$, and the exponent modulo 120 for the disjoint $P_0$-root. Blank entries are outside these particular formulas.

## Reproduction and review

Run from the extracted directory using Python 3.12 and the standard library.

~~~text
python -B s4_checks.py
python -B s4_checks.py --csv
~~~

The [script](s4_checks.py), contract (earlier working file), run record (earlier working file) and [output](s4-audit/stdout.txt) document the finite checks. They include all 73 orbit labels with centered multiplicities, the nine 4,096-term cubic residue sums of S4-interior §3, 16 small norm determinants, semilinear radicals, chain masks and the four octic standard sums. Some columns are evaluations of the proposed formulas. The tests cannot decide whether an identity of Whittaker functionals or a change of field in the proof is justified.

I used separate AI calculations and review passes. Corrections include keeping the multiplicity eight on the left of the tensor comparison giving Swan fourteen in S4-wild §1, projecting onto the unramified linear part in the commutator test of S4-contact §1, and retaining the shift of the inducing quadratic sign in S4-contact §3. The most useful further checks are the application of R at the weak cut and the choice of Whittaker vectors in S4-contact §3.1 and S4-types §7, the octic Tate calculations and wild group dichotomy of S4-wild §§3–6, and the passage from the lower comparison to the repeated types. I have not verified all the underlying preprints or established priority.

## Source versions and preservation

I used the local copies of [Ueda R](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf) and [Ueda Q](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf). Their respective SHA-256 digests are given below.

~~~text
69abbf709659bd9c2b81b2a013d65ccb89d4ef07908a757790f0c817aab0f34a  GLn_Red.pdf
b36826fee5b22abab592718be24c7159a8f231b9a78bf801852a3a71df69c028  GL4_Complete.pdf
~~~

All 88 members of the prior archive are retained byte for byte. The previous archive digest is 3f5980f803798a8548840a4bbc7e149ac13b7c1ce45e7ba091e8f2fa4a6b214c. The new SWAN4-SHA256SUMS.txt covers the other members of the new archive.
