# The remaining dyadic field at Swan conductor one below the rank

30 December 2026 · Research draft for independent review

[Main proof](S7q-assembly.md) · [Twist comparison](S7q-twists.md) · [Higher tests](S7q-upper.md) · [Swan eight](S8-orbits.md) · Computational record (earlier working file) · [Previous checkpoint](START-SEVEN.md)

## What changed

The previous argument left $\mathbf Q_2$ open. I now obtain a proposed comparison over **every nonarchimedean local field with residue field exactly $\mathbf F_2$**, including $\mathbf Q_2$, in these four cases.

| Rank | Swan of the large representation | Ranks of the tests | Test conductor |
|---:|---:|---|---|
| 8 | 7 | 1–4 | Unrestricted |
| 10 | 9 | 1–5 | Unrestricted |
| 12 | 11 | 1–6 | Unrestricted |
| 14 | 13 | 1–7 | Unrestricted |

I match irreducible Weil representations to supercuspidals, preserving determinant as center, the standard root and both local factors against those tests. I use the proposed smaller-rank constructions of [Through-seven](Through-seven.md), including the cited preprints of Fukuhiro Ueda, the split integrals of [S7-upper](S7-upper.md) and the equal-characteristic Fourier proof in [S7-fourier](S7-fourier.md) and [S7-reciprocity](S7-reciprocity.md). No rank-eight correspondence is assumed to identify the rank-eight partners. The proofs remain subject to outside mathematical review.

In rank eight this completes the proposed **Swan-seven step**, all 64 families and all 512 centered classes. Combined with the earlier layers it gives the proposed bounded result $C_F(8,7)$. The [three-probe decoder](s7_decode.py), [family table](swan-seven.csv) and [centered table](swan-seven-centered.csv) are unchanged. The new argument establishes the additional pair comparisons without relying on the delicate simultaneous lifts of the explicit primitive towers.

## Why the missing comparison works

There is no two-digit ring identification between $\mathbf Q_2$ and $\mathbf F_2((t))$. The obstacle was real for a direct comparison of the individual high characters. I instead compare their effect on a virtual representation of dimension zero.

The result I use is [S7q-twists (2)](S7q-twists.md). Suppose the smaller representation difference $V$ has all breaks below the truncation length $a$. Twist by a character of break $m\ge a$. It suffices to match the character on the last $a$ principal-unit digits, from depth $m-a+1$ through $m$. For a single inducing field, averaging leaves one common unit class. The additive value at its representative can change across the two characteristics, but it occurs in both the numerator and denominator of the local quotient. Canceling it first leaves precisely the shorter character and trace calculations the truncated fields can compare.

This gives the level-one result for every residual part, and the deeper result for line inductions with permutation breaks below one. For higher jumps I use [S7q-upper §§2–6](S7q-upper.md). The two key steps are restriction to a field whose first jump is at least one, where the rank and Swan of the large entry survive, and a conductor bound from the ratio of two conjugate inducing lines. The rank-six argument also changes the quadratic inducing field in two specific cases. The proof includes all the former rank-eight gaps at levels $1,5/4,4/3,3/2,5/3,7/4$.

For orientation, the new parts of the argument can be read in the following order.

1. [Assembly §§2–4](S7q-assembly.md) identifies the two places where a level-one twist is needed, including the comparison of **lower** test labels.
2. [Twists §§2–5](S7q-twists.md) verifies tower compatibility and the shortened Tate sums. The transformed truncation length is essential here.
3. [Upper §§3–6](S7q-upper.md) treats the finite list of possible wild degrees for tests through rank seven. The classification is a proof step, separate from checking the numerical inequalities.
4. [The direct cubic calculation](S7q-cubic.md) and [the octic higher-test calculation](S7q-deep.md) give additional approaches for the 44 octic families. The main proof does not depend on either supplement.

## Computational evidence

Use Python 3.12 with assertions enabled from the extracted directory.

~~~text
python -B s7q_checks.py
python -B s7_checks.py
python -B s7_decode.py 0 2 6 0
~~~

The new contract (earlier working file), manifest (earlier working file) and [stored output](s7q-audit/stdout.txt) cover the following finite assertions.

* [The twist test](S7q_twists.py) directly sums over **all** unit representatives for 21 choices of base ramification, extension and break, through inducing break eleven. It uses $t^a=2$ for $a=1,2,3$, and $u^e=t(1+u^g)$ or $u^e=t$ over that base. The comparison field has the corresponding binary series equations. Traces and norms are computed from integral multiplication matrices. In mixed characteristic the sign character on a Laurent expansion in $t$ takes the ordinary $2$-adic phase of half the coefficient on the basis vector one. The two sums are accumulated separately for each residue class modulo the inducing depth $b$. Cross-multiplication of the resulting vectors in the ring of 64th roots verifies the ratios simultaneously for all $2^{b-1}$ unit characters by finite Fourier inversion. The exterior factor of the lower character is common. This calculation omits the averaging shortcut in the proof.
* There were **100** matched pairs of twists and **2,669** comparisons counted over all lower unit characters. In **48** of the 100 pairs even the raw denominator unit sums differed, confirming that the cancellation matters.
* [The cubic script](S7q_cubic.py) checked **1,232** mixed-characteristic Tate sums on the explicit octics. The first 176 give the predicted level-one quotient. The remaining 352 and 704 give one at $4/3$ and $5/3$.
* [The driver](s7q_checks.py) also checks the numerical quadratic and quartic cases used in the proof, the low conductor counts and the decomposition at Swan eight.

The completed checks are finite evidence. They do not certify Deligne's functoriality, the character induction arguments, Fourier stationary phase, the split integrals or the smaller-rank inputs. Separate AI readings challenged the tower comparison, the quadratic change of inducing field and the projective ramification analysis. They are not human refereeing. I would prioritize [S7q-twists §§2,4](S7q-twists.md) and [S7q-upper §§4–6](S7q-upper.md) in an external proof audit.

## What is still open

The next layer [at Swan eight](S8-orbits.md) has 9,324 rank-eight families. Scalar twisting of all the lower rows gives **291 families and 1,446 centered lifts** of that layer. The other three digit-orbit lengths contribute 348, 1,035 and 7,650 families. I have counted those inputs without establishing all their pair identities.

The arithmetic twist lemma is general in its stated domain. The higher-test reduction in this draft uses the test-rank bound seven. These results do not provide an all-conductor construction in unrestricted rank or over all residue fields. In particular the hypotheses of Ueda's Theorem B still require a compatible unequal-prime-power comparison across finite extensions.

The preceding archive Local-Langlands-Swan-Seven.zip has SHA-256 digest da135898bd51975a5218fc9567486abb4050c4863b4519a09f299a8cc14c20f8. Its 237 files are preserved byte for byte. SWAN7Q-SHA256SUMS.txt lists every other member of this package.
