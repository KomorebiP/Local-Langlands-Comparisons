# A Fourier construction at Swan conductor one below the rank

30 December 2026 · Research draft for independent review

[Uniform proof](S7-reciprocity.md) · [Arithmetic Fourier calculation](S7-fourier.md) · [Split construction](S7-upper.md) · [Two-digit transfer](S7-transfer.md) · [64 families](swan-seven.csv) · [512 centered lifts](swan-seven-centered.csv) · [Previous checkpoint](START-TORSION.md)

## 1. What I obtain

I propose a construction for even rank $n$ at Swan $n-1$. I use the ordinary pair, geometric reciprocity, a fixed prime and an additive character of conductor ideal the maximal ideal. My output pairs irreducible complex Weil parameters with supercuspidal representations. It preserves determinant as central character, commutes with unramified twists and matches the $L$ and epsilon factors against **every irreducible test of rank at most $n/2$**, at arbitrary test conductor. The assumptions and the scope of this statement matter.

| Field and scope | Status in this draft |
|---|---|
| $\mathbf F_2((t))$, any even $n$, Swan $n-1$ | Conditional on the two lower-rank compatibilities and the normalizations in [S7-reciprocity §1](S7-reciprocity.md) |
| Mixed characteristic, residue $\mathbf F_2$, $v_F(2)\ge2$ | Same conditional statement by [length-two transfer](S7-transfer.md) |
| On those fields, $(n,\mathrm{Sw})=(8,7),(10,9),(12,11),(14,13)$ | The proposed [through-seven construction](Through-seven.md) supplies the lower inputs. These conclusions inherit its assumptions and review status. |
| $\mathbf Q_2$, rank eight, Swan seven | Proposed identification on all 64 orbits by the standard root, all lower tests and seven regular level-one line probes. The full comparison is open here. |

These conclusions use local types and integral calculations from [Ueda R](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf), the lower-rank work including [Ueda Q](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf), and [Laumon's Fourier theory as explained by Katz](https://web.math.princeton.edu/~nmk/old/travlaumon.pdf#page=11). I do not assume a correspondence in the target rank to choose the partners. The Fourier argument uses sheaves on a curve, the canonical extension and a global product formula. It is independent of a global automorphic realization in these steps. I make no claim of a new proof of the entire local Langlands correspondence, of priority, or of a verified theorem. The two Ueda preprints, the through-seven argument and the new deductions require mathematical scrutiny.

## 2. The construction in three operations

1. **Read a single character.** Over the equal-characteristic field a local Fourier transform changes rank $n$, Swan $n-1$ into rank one, Swan $n-1$. After removing unramified freedom the inverse of the resulting line is a primitive character $H$ of $1+T\mathbf F_2[T]$ modulo $T^n$. Equivalently use the normalized factors against regular level-one lines induced from unramified extensions.
2. **Construct the split type.** Write $n=2b$. Read the coefficients $a_i$ from $H(1+T^{n-1-i})=(-1)^{a_i}$ for $0\le i<b$. Form $A_*(T)=\sum_{i=0}^{b-1}a_iT^i$. Use $x^n=tA_*(x)$ and $B=x/t$ with the optional separable correction in [S7-upper §2](S7-upper.md). The logarithmic derivative formula there gives every field-unit value of the inducing character. Its high digits have exactly the required strict trace restriction.
3. **Choose the lift and check the pairs.** The common centered standard root satisfies $W^n=H(A_*)$. Its value selects one of $n$ centered lifts. The normalized level-one factors are values of $H$ and the deeper ones are one. For a centered lower test $Y$ the key identity is
$$
               \frac{W(X\times Y)}{W(X)^{\dim Y}}=H_Y(A_*).
$$
Here $H_Y$ is read from level-one probes of **the smaller representation**. I derive the same expression by Fourier transform and by the split integral in [S7-reciprocity §§2–3](S7-reciprocity.md). In either derivation only the shorter unit quotient modulo $T^{\dim Y}$ is required. In the Fourier calculation the tame comparison with identical local behavior at the opposite puncture removes the unknown constant. In the integral the reciprocal polynomial of $x$ supplies the logarithmic derivative.

The absolute argument just described does not need the explicit octic towers. There is a second proof of the lower step at rank eight by ratios and three computed octics in [S7-fourier §§5–6](S7-fourier.md). The calculations share the Fourier input, so these are complementary checks.

## 3. A concrete decoder at rank eight

For a regular digit $d$ in the extension of degree $f$, take the induced line with top character given by the absolute trace pairing with $d$. Write $L_d$ for the test and encode $\prod_{i=0}^{f-1}(1+T/d^{2^i})$ by its binary coefficient mask. In the table H3, H7 and H11 are the exponents modulo eight of $W(X\times L_d)/W(L_d)^8$ for masks $3,7,11$, respectively. The three polynomials are $1+T$, $1+T+T^2$, $1+T+T^3$. These require ranks one, two and three. A mask in a column heading is a polynomial, not a conductor or a rank.

Write $p=\mathrm{H3}$ and $q=p+\mathrm{H7}\bmod8$. Multiplying the first two polynomials gives $1+T^3$, and
$$
 \frac{(1+T)(1+T^3)}{1+T+T^3}
       =(1+T^4)(1+T^5)(1+T^6)\pmod{T^8}.
$$
Hence $4b=-3p-q-\mathrm{H11}\bmod8$, where $b$ now denotes the **middle binary coefficient** in $1+aT+bT^2+cT^3$. Also $c=p\bmod2$, $a=q/2\bmod2$. Invalid divisibility is detected. Read the remaining two unit exponents by [S7-upper (4)](S7-upper.md).

For instance, run the following from the extracted directory with Python 3.12 and assertions enabled.

~~~text
python -B s7_decode.py 0 2 6 0
~~~

This gives family O.1.0.0.1.0 and split data $(a,b,c,U8,V8)=(1,0,0,0,2)$. The fourth argument is optional and is the standard root exponent modulo **64**. Without it the decoder returns all eight possibilities. The identifiers in [the table](swan-seven.csv) are O.$g.h.j.l.r$ for [the 44 octics](S7-octic.md), I.$d.j.b$ and P.$e.k.0$ for the sixteen quartic inductions, and H.$e.f$ for the four primitive towers of [S7-wild](S7-wild.md). The last zero on a P label is padding. U8 and V8 are exponents of $\zeta_8$ on $1+x,1+x^3$ respectively. I8 is the exponent of $W^8$. All other phase columns there are exponents modulo eight. The lower columns are the normalized $Q_Y$ of [S7-matrix §1](S7-matrix.md). The omitted lower columns are constant one or equal to D.

## 4. Evidence and boundaries

[The computation](s7_checks.py) and its contract (earlier working file) are reproducible by the following commands. The first compares against both stored tables. The second regenerates them.

~~~text
python -B s7_checks.py
python -B s7_checks.py --csv
~~~

The run manifest (earlier working file) and [output](s7-audit/stdout.txt) record a completed run. It checked all 64 families and 448 regular level-one quotients against [the octic line sums](S7-lines.md) and [the other twenty families](S7-wild.md). It also checked 88 octic cubic tests and 176 octic quartic entries, the centered lift counts, all possible decoder triples and all 512 centered rows. Independent full unit enumeration checked 44 binary and four quadratic-residue sample sums in the octic line calculation. Of the 35 triples from the seven probes, 24 separate all families. No pair does, even with $W^8$. This minimality is relative to that probe set. Lower tests alone with $W^8$ give only 23 groups.

An exact discrete Fourier calculation checked the finite standard-root coefficient identity on 5,461 primitive characters over the seven even ranks from two to fourteen. That is a check of a finite polynomial identity. It does not certify stationary phase, the integral comparison, transfer, or comparison in any higher rank. Internal second readings caught the need for the smaller standard-root normalization and the alternating punctual stalk in the arithmetic transform. Both are explicit in the proofs. External review remains outstanding. In particular the simultaneous lifting argument for the mixed primitive towers in [S7-wild §8](S7-wild.md) warrants an independent proof check.

## 5. Where to continue

For $\mathbf Q_2$ at $(8,7)$ first compare all tests of level one with nontrivial residual part, including the ramified cubic case. Then treat $5/4,4/3,3/2,5/3,7/4$ as in [S7-transfer §3](S7-transfer.md). For the quartic inductions it may help to restrict to the quartic and compare the rank-two inducing parameters against the restricted test. For the primitive rows one can try the tame ninth restriction and the octic line there. These are routes to test. The two-digit argument fails on $\mathbf Q_2$ because its length-two ring has characteristic four.

For the general program the major issue is conductor and field coverage. At Swan $n-2$ the inverse Fourier rank is already two. At slopes at least one the same reduction to a line is unavailable. The present result concerns the single conductor $n-1$. It does not furnish the compatible unequal prime-power comparisons over all required extensions in Ueda's Theorem B.

This package keeps the 213 members of the [Swan-six checkpoint](START-TORSION.md) unchanged. The new checksum list is SWAN7-SHA256SUMS.txt.
