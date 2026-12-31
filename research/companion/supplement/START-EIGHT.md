# Rank eight and the second Swan layer

Research update · 30 December 2026

**The main argument is in [Binary-two](Binary-two.md).** I obtain a proposed local construction through Swan conductor two at **every power-of-two rank** over fields with residue field $\mathbf F_2$. This includes $\mathbf Q_2$ and $\mathbf F_2((t))$. At rank eight it gives the comparisons against all supercuspidal tests of ranks one through four, even with arbitrarily large test conductor, using the available lower-rank maps. An arbitrary character twist of one of these larger rows can be handled by moving the twist to the test.

The two bounds play different roles. The [earlier proposal](Through-seven.md) allows arbitrary Swan conductors on both sides through rank seven over every field of residue characteristic two. Here I allow arbitrary powers of two as ranks and restrict the **large** entries to Swan at most two before twisting, with only two residue elements. In particular the result in rank eight does not cover an irreducible entry of Swan three.

## The five new rank-eight orbits

Normalize determinants and centers at a uniformizer. Let $D_4$ be the Swan-one rank-four test with determinant and root one. The table uses the ordinary pair conductor. The standard conductor of every new row is ten.

| Inertial class | Number of normalized lifts | Conductor against $D_4$ | Rank-three Swan-one correction |
|---|---:|---:|---:|
| $B_*$ | 4 | 38 | $+1$ |
| $P$ | 8 | 39 | $+1$ |
| $B_0,B_1,B_2$ | 12 total | 40 | $-1$ |

The [24 entries](rank-eight.csv) record the standard and $D_4$ central values as exponents $j$ giving $\exp(2\pi\sqrt{-1}\,j/48)$. The last column multiplies the eighth power of the rank-three test root. The ordinary conductor against $D_4$ and the two central values distinguish every entry. The table lists formula values. The direct finite checks do not integrate every matrix coefficient.

### Why the exceptional row matches

In equal characteristic take $u^8=t(1+u)$ and induce the sign character associated to $X^2+X=1/u$ from $F(u)$. The [arithmetic construction](Eight-arithmetic.md) shows why the result is irreducible even on wild inertia. The other characteristic follows by transport below break one. On the matrix side the [finite Fourier calculation](Eight-matrix.md) gives an orthogonal model on the eight odd-weight strings of length four. It has the same unramified quadratic center and standard root $-1$. The test $D_4$ chooses the relative sign because its pair Swan is seven. After normalizing, the two sides satisfy
$$
 g=W(P\times D_4),\qquad g^8=-1,\qquad W(P)=-g^{-2}.
$$
On the arithmetic side the cross denotes tensor product. This describes the eight possible lifts and which two values have to agree on the same lift.

### Where the other comparisons are proved

* [Separated levels](Separated.md) gives the matrix identity at and beyond twice the level and computes the extra sign for $8$ against $3$. [Eight-arithmetic §§4–6](Eight-arithmetic.md) gives the endpoint argument and the arithmetic sign.
* [Equal levels](Equal-eight.md) treats both torsion-two cases by the split Rankin–Selberg functional equation. [Binary-two §3](Binary-two.md) supplies their arithmetic factors in all indicated ranks.
* [Deep tests](Deep-test.md) compares tame and Swan-one entries with a principal series at arbitrary positive test depths.
* [Four revisited](Four-revisited.md) proves the 29 comparisons for which [the previous table](Fifty-seven.md) invoked Ueda's full quartic theorem. Together with the previous 28 direct arguments this gives a second derivation of all 57 without that theorem. This derivation still uses the local rank-two correspondence and [Ueda's split integral calculations, R §§7 and 18.7](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=40). The [quartic theorem](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GL4_Complete.pdf#page=5) is used when supplying arbitrary-depth rank-four tests at rank eight.

## Frontier and review

The ordinary complex correspondence is established. The target here is an independent arithmetic construction using local methods. The arguments are research drafts, with AI cross-checks of key steps. I have not verified every upstream proof, sought expert review or established priority. The rank-three norm review corrected the valuation of a nonzero conjugate difference from twelve to **four**. The required congruence and sign survive. The computation below checks the norm by a separate polynomial determinant.

The most direct continuation is the binary rank-eight Swan-three family. The conductor is eleven, and the next issue is to construct its arithmetic entries and match them to their matrix representatives. Since the exponent three is coprime to eight the standard root already separates unramified lifts within an orbit. This observation does not identify the orbit. At the level of [the original prime-power criterion](Prime-power-test.md), unbounded Swan conductors and general residue fields remain essential. [Paper XI's prescribed packet construction](Packet.md) has separate input and placement requirements.

I include two further directions as separate drafts, neither used to prove Binary-two. [Quartic pairs](Quartic-pairs.md) explores all-depth families using multiplicity and nontrivial unramified self-twists. Its use of Part 6 of R needs a separate audit. [Intervening ranks](Intervening.md) gives the additional matrix targets outside the power-of-two tests and isolates a sign question starting at $16$ against $6$. Its [higher odd-rank calculation](Eight-odd-extra.md) needs independent review.

## Checks and history

Run the following from the package directory with Python 3.12 and the standard library.

~~~text
python -B eight_checks.py
python -B r4_table.py
python -B r4_shell.py
python -B phase_checks.py
python -B verify.py
~~~

The [new script](eight_checks.py) checks the eight-dimensional model, 256 group words, the rotation, both signs, a norm polynomial, the residue sums before and after reduction, selected shift inequalities, and the 24 lift labels. The unreduced sums over $4^7$ units give numerator and denominator $(4096,4096)$ once and $(-4096,4096)$ twice. See the contract (earlier working file), [output](eight-audit/stdout.txt) and execution record (earlier working file). These are exact finite tests of steps in the proofs.

All 56 members of the previous archive are retained byte for byte, including its overview (earlier working file). Its SHA-256 is 41f285a25e28e5d6430fd8b8ebccb7fb956014577469d9a691256399413f435c. Earlier status statements and the proof routes in the old CSV describe those checkpoints. EIGHT-SHA256SUMS.txt covers all other members of the new archive.
