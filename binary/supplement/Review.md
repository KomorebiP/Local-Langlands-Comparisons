# Scope and evidence

**Claim under review.** Paper XI's current towers, together with the explicit primitive and quaternion comparisons of Research XVI.1, provide PP1–PP3 of Ueda's Theorem A in all powers of the residue characteristic.

**Verdict — refuted for those explicit families.** The rank-eight, Swan-one example in [Tower §5](Tower.md) is absent from their matrix outputs. A character twist of an XI tower has level of reduced denominator two or one in this case. The example has level $1/8$. The primitive family has nontrivial unramified self-twists and the example has none. This refutes exhaustion by those specified families. The general catalogue is a different construction.

## Separate positive result

The [reconstruction proof](Reconstruction.md) and [finite bound](Swan-bound.md) are research arguments with explicit external dependencies. Here is the evidence for each step.

| Obligation | Assessment |
|---|---|
| Prime-power heights versus coverage | Checked against Paper XI main TeX §§16, 19, the named tower and character appendices and the PP conditions on pp. 6–7 of [Ueda's reduction](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=6). |
| One comparison with a previously specified simple character and center | [Tower §§1–4](Tower.md) derive it on the matrix side using [Bushnell–Henniart §§4–5](https://arxiv.org/pdf/1510.01528v2#page=17) and local converse. The numerical example tests the exponents. It does not evaluate the two absolute rank-eight epsilon phases. |
| Simultaneous existence in characteristic zero | External. I checked the fixed-extension proposition and its argument in [Carayol §§4.3–4.6](https://www.numdam.org/article/SB_1998-1999__41__191_0.pdf#page=20), the detailed account of Henniart's proof. I did not reprove the global induction or audit the entire original article. |
| Simultaneous existence in positive characteristic | [Function fields](Function-fields.md) derives the comparison using [Katz 1.4.11](https://www.numdam.org/article/AIF_1986__36_4_69_0.pdf#page=15), [Lafforgue VI.9(i)](https://www.laurentlafforgue.org/math/fulltext.pdf#page=158) and functional equations. It checks supercuspidality by the polynomial calculation in §4. Global automorphy is imported. |
| Local calculation | [Local computation](Local-computation.md) gives written algorithms. I checked the catalogue construction and the unequal-rank functional equation including the sign against [Jacquet–Liu §2](https://arxiv.org/pdf/1601.03656#page=6). General finite group, field, lattice, character and integral computations have not been implemented here. |
| Separation, common enlargement, counting and passage between prime powers | Passed a separate reasoning review of Reconstruction §§1–7 conditional on the stated leaves. Sources include [Jacquet–Liu 1.3](https://arxiv.org/pdf/1601.03656#page=2) and [Henniart 1.2](https://www.numdam.org/article/ASENS_1988_4_21_4_497_0.pdf#page=3). I made explicit the common enlargement for an arbitrary extra test, the field quantifier and the scalar ordering convention. |
| Finite table coherence and bound | Passed a separate reasoning review conditional on the stated leaves. [Deligne–Henniart 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) needs strict inequality, hence the boundary test is retained. [Ueda's half-rank theorem](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/Half_rank.pdf#page=2) applies after taking all ranks. The no-deeper-test statement concerns individual irreducible Weil and supercuspidal tests. |
| Direct calculation | [First table](First-table.md) is self-reviewed. The local quaternion identities in [XVI](inputs/Quaternion.md) are prior written inputs. The rank-two exhaustion uses the numerical theorem and [Bushnell–Henniart §2.2](https://arxiv.org/pdf/1302.4304#page=6). |
| Unrestricted local existence and realization of supplied packets | Open in this project without the global inputs. A proof of the ordinary correspondence does not automatically solve the specified packet realization problem. |

Two fresh-context agent reviews addressed the central implications, one per argument. The review of Reconstruction §§1–7 covered the text before §§8–10 were appended and the clarifications above. The Swan review covered revision a34ada1dc280 before the individual-test wording was made explicit. Other contributors developed the tower, function-field and local-computation arguments. These are internal model-assisted reviews. No external referee, formal proof checker or novelty determination is represented.

## Replay and version record

Run this in the extracted directory with Python 3.10 or later.

~~~text
python -B verify.py
~~~

Compare the output with checks.json (earlier working file). The script verifies source digests, the tame finite-field sums and the Whittaker unit-digit calculation after the support reduction. It normalizes the imported wild phases, matches the three rows in all six orders, and rejects a changed sign even in an omitted column. It checks 1,940 tower tuples and 7,784 stages for $p=2,3,5,7$, heights up to five and final index at most twelve, and 528 segment length pairs through 32. These are finite arithmetic checks only. The general theorem does not follow from the samples. The program requires no network access.

The manifest (earlier working file) fixes the delivered files apart from itself. The linked Ueda PDFs used in this comparison had the following SHA-256 digests.

~~~text
69abbf709659bd9c2b81b2a013d65ccb89d4ef07908a757790f0c817aab0f34a  GLn_Red.pdf
6ddcb51fef600457e3f3b1953357cfa83579676f3ce8405ce65b0ae2616b040b  Half_rank.pdf
~~~

Use the earlier source archive for cross-volume references. A change to an input or to the normalization of gamma factors requires rechecking the dependent comparisons. No edits were made to the published manuscript or the original research folders.
