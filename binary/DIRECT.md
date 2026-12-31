# Binary rank eight • direct comparison

Komorebi P. · Research supplement · 30 December 2026

[New paper, 12 pages](output/pdf/Binary-Local-Factors-Direct.pdf) · [Illustrated manuscript, 61 pages](output/pdf/Binary-Local-Factors.pdf) · [Supplement source](supplement/workdirect/Direct.tex) · [Lean additions](publication/lean/BinaryLL/Direct.lean) · [Audit](publication/evidence/build.txt)

## Result and dependencies

The new paper addresses the final pair identities of Corollary 14.5, for residue field of cardinality two, rank eight and Swan eight. It uses lower-rank local Langlands through degree four, analytic unramified induction, global ingredients and the split integral calculations specified in §§4–5. Theorem 6.1 is relative to those inputs. The earlier Theorem 15.1 uses rank-eight local Langlands itself. We keep the earlier article intact. All conclusions concern this bounded setting. We make no claim of a complete construction in every rank, of an exclusively local proof or of full formal verification.

| Earlier item | Argument in this supplement | Scope |
|---|---|---|
| §8.2(1), counts | Illustrated §15.1, supplement Table 1 and Lean division | The finite inversion is checked. The numerical theorem and Clifford theory are inputs. |
| §8.2(1), scalar comparison | [Induction](supplement/workdirect/induction.md) for 171 families and [Fourier reduction](supplement/workdirect/Scalar.md) for 120 | The broad assumption about all lower Swan comparisons is replaced by layer calculations and the named split inputs. |
| §8.2(2), lower partners | [Ordered pairs, detectors and signs](supplement/workdirect/Smaller.md) | The local assignments use the cited smaller-rank results. Analytic induction separately uses all lower pairs, including ranks (4,4). |
| §8.2(3), nonbinary digit | [Projection identity and compact induction](supplement/workdirect/induction.md) | Bypasses the intermediate rank-eight integrals for the final identity on 9,033 families. It does not certify each historical integral. |

For a referee, the main checks are the characteristic-two isolation in the projection identity, the stalk and determinant corrections in Theorem 3.1, the weak row transport in Lemma 4.1, the Swan-four sign evaluations in [S4-types §7](supplement/S4-types.md) and the reverse integral in [SixGraph §2](supplement/workdirect/SixGraph.md). The Bushnell–Henniart lifting corollary used for the specific compact types is an imported theorem. We did not independently audit the full 2003 proof.

## Calculations by residual Swan

* [Swans one, two and three](supplement/workdirect/Low.md) give six families by iterated transformation.
* [Swan four](supplement/workdirect/Four.md) gives six families with a common orientation across test columns.
* [Swan five](supplement/workdirect/Five.md) gives sixteen families by cubic induction and Tate sums.
* [Swan six](supplement/workdirect/Scalar.md) and [the graph integral](supplement/workdirect/SixGraph.md) treat the 28 families with one self-twist. The numerical comparison of their 224 centered lifts precedes all reads of the historical tables.
* [Swan seven](supplement/S7q-assembly.md) uses §§1–4 with [reciprocity](supplement/S7-reciprocity.md) and [the split formula](supplement/S7-upper.md). The new argument does not invoke the assembly assumption in §5.

The previous [edition guide](ILLUSTRATED.md), [identification notes](IDENTIFICATION.md), comparisons and working papers preserve earlier claims and limitations. In particular the historical formal count applies to the earlier project. The seven new lemmas bring the combined audit to 372 public theorems across 26 modules. The two versions of Direct.lean are identical. The build uses the copy in publication/lean/BinaryLL.

## Replay

Use Python 3.12, Lean and Lake 4.34.1 and Tectonic. Run from the extracted root.

~~~text
python -B check_files.py
python -B supplement/workdirect/middle.py
python -B supplement/workdirect/scalar_six.py
python -B publication/verify.py
python -B publication/check_figures.py
tectonic supplement/workdirect/Direct.tex
~~~

The first command checks the distributed files before building. The middle-layer scripts use only the Python standard library. They check the numerical consequences under the formulas in the notes. The input tables are unchanged. The Lean audit checks the seven additional declarations, including the conditional extension from measured values, the block elimination and the two-bit cancellation. It does not derive local factor identities from definitions of representations or sheaves. The accompanying [replay transcript](publication/evidence/direct.txt) and [axiom report](publication/evidence/axioms.txt) distinguish the two checks.
