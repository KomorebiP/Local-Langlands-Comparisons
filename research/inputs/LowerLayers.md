# Lower rank-eight layers used in Corollary 19.3

30 December 2026 · Assumption and source record

The four drafts listed below propose local constructions for the complex correspondence at rank eight over every nonarchimedean local field with residue field of size two. The input used for each listed Swan conductor is a bijection between irreducible Weil rows and supercuspidals, preserving the determinant as central character, commuting with unramified twists and matching ordinary L and epsilon factors against all irreducible tests of ranks one through four, with no limit on test conductor. The smaller rows are paired by the compatible local maps used in Theorem 1.4, with geometric reciprocity. This record compares the statements. We use the four comparison statements as assumptions. Their proofs have not received a complete independent check here.

| Swan | Source and location | Inertial families | Needed beyond Corollary 19.1 |
|---|---|---:|---:|
| 2 | [Binary-two.md](../companion/supplement/Binary-two.md), opening assertion 2 and Section 1 on the assignment | 5 | 5 |
| 4 | [Binary-four.md](../companion/supplement/Binary-four.md), Section 1 | 73 | 70 |
| 5 | [Binary-five.md](../companion/supplement/Binary-five.md), Section 1 | 16 | 16 |
| 6 | [START-TORSION.md](../companion/supplement/START-TORSION.md), Section 1, including the preceding torsion-two calculation | 98 | 98 |

The comparison in these drafts uses the quadratic input and Ueda's reduction through three and his separate quartic construction. The Swan-two draft uses the smaller system of Through-seven. At ranks through four local converse forces agreement by induction. The full Swan-four assignment can therefore be used in the conditional result. Its three families already treated here must have the same partners. For Swan six the source splits 98 as 70 plus 28. No inference of the required identities from the counts is made.

## Overlap with the companion

The [companion paper](../companion/output/pdf/Binary-Local-Factors.pdf) takes all 291 scalar comparisons as inputs in §8.2. The earlier working count of 9,036 included those 291. Theorem 14.4 and Corollary 14.5 incorporate the last 288 quadratic-digit families with positive residual Swan conductor. These same 9 + 135 + 144 families occur in §§12–14 here. Thus both papers study the same 9,324 families. The present argument supplies 102 scalar families under its local inputs. It gives 9,033 + 102 = 9,135 before the additional assumptions above. The remaining 5 + 70 + 16 + 98 = 189 account for the difference.

The finite table also including smaller ranks through seven uses the proposed system of [Through-seven](Through-seven.md). That further assumption is separate from the conclusion for rank eight at Swan eight.

A possible independent check on one of the five is to take a tame multiplicity of two on the quartic Swan-one row. At equal level the self-pair constant occurs squared in the interpolation formula of Section 11. To use this strategy one still needs to compare its conductor, check its phase under the functional equation, identify the one-copy type, and check the disjoint replacement. The route is recorded separately from the assumptions. The Swan-two draft already gives a proposed treatment of the entire layer.

## Provenance

These SHA-256 digests identify the supplied files relative to the root of this edition. In the earlier working copy of START-TORSION.md the digest was 894a68dbc6a0206e224852783b3ea61dbfc3e83d6603383897e432573332a4b2. Line 72 of the released copy identifies two earlier files that were omitted from that release. The mathematical statements agree.

~~~text
40bbfcc94a25adfd2be24ebfaf1f083295467044ba1ce4307ee78015632ec748  companion/supplement/Binary-two.md
f97d22d790ae7cf7d1d1d6f83b2206faa1f069014490da9633fba9dffe06d656  companion/supplement/Binary-four.md
3c27ca6c83aa07815a0d10b8d2293c62c34394081c1881ea9e50a9f7b379006c  companion/supplement/Binary-five.md
07ba73b7cb151fc9ea520dd91e2da9300b38d2360a032426119da8bfc237e069  companion/supplement/START-TORSION.md
663c27849f4358732d4257495f28ed798fd1d3d4385b04edc021d0d564e2e5b6  companion/supplement/Through-seven.md
92383a5a9cb9ee9bc08255712008f5a66c0bb07f718636f87d20118c72aef56d  companion/supplement/S8-orbits.md
7d080ffcf547c75fe609ba82965f960cbb621a31f7edeb21f0a0e04bbdd40337  companion/publication/WILD675.md
1dce598693392db3f915362b221c74cba8227c903252b92f062f7f4faf606df1  companion/output/pdf/Binary-Local-Factors.pdf
~~~
