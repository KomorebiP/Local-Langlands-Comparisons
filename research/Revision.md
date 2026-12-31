# Revision record

**Reciprocal cuts and joint moments of local factors in the local Langlands correspondence for general linear groups**  
Komorebi P. · 30 December 2026

## Illustrated edition

We have added the local Langlands correspondence to the title of the main paper and its PDF metadata to identify the application. The companion retains its original title. We added thirteen TikZ figures to this paper and eight to the companion, with nearby reading cues, captions and direct navigation from the PDF bookmarks. The [visual guide](output/pdf/LocalLanglandsFigures.pdf) reproduces all twenty-one drawings in the order of the proofs. Its examples share the hypotheses of the surrounding results.

The preceding edition had 83 and 45 pages. This edition has 88 and 49. The prior theorem and proof text is retained, with additional illustrations and explanations. The Lean sources and finite calculations are unchanged. We updated the companion's page references, PDF and checksums and kept the earlier distribution separate.

## Changes in the preceding preprint

We use the first-person plural throughout the article. The abstract states the two rank-eight counts separately. The introduction now compares the hypotheses with those of the [companion paper](companion/output/pdf/Binary-Local-Factors.pdf). The linked contents page lists the twenty sections and the references.

* In §1 we specify the ranks in the normalized ratio and distinguish the response in §15 from the original ratio.
* In §5 the lifted constant coefficient must be a unit. The linear Artin–Schreier character is defined over the unramified extension of degree d. Its digit has degree d over the ground residue field.
* In §9 an unramified twist with nonzero prime value z multiplies the standard epsilon factor by z^s and its phase by (z/|z|)^s. The original phase formula holds between centered lifts because z^n = 1. This correction preserves the matching argument and counts.
* In §17 we specify which split calculation controls a tame change of detector. Section 20 separates the probe argument at levels in (1, 2] from the strict cut above two. It distinguishes the three numerators in §14 from their normalized averages.
* The [lower-layer record](inputs/LowerLayers.md) gives the exact comparison statements, including the Swan-four overlap. The earlier count of 9,036 in a working note preceded the treatment of the 288 wild quadratic families in the companion.
* The Lean proof sources are unchanged from the preceding draft. The [checker](formal/KernelCheck.lean) now checks module paths, duplicate declarations and the exact seven omitted compiler helpers. The [verification script](formal/verify.py) supports a fresh build and compares its results with the recorded digests and counts.

## Mathematical changes retained from the previous draft

Theorem 1.4 lists PP1–PP3 among the inputs through rank three. Section 17 compares split values before applying converse, including the short ranges treated in §18. Lemma 18.2 gives two further coefficients of binary generation. Proposition 18.3 extends the probe comparison subject to its lower hypotheses. The rank-five example establishes an ambiguity for abstract characters. Proposition 19.4 derives the cubic comparison from the shifted quartic conductor at Swan two. The quartic comparisons and the five assignments remain assumptions of Corollary 19.3.

## Supplement

The common archive includes the full released companion under `companion/` with its own file inventory. The six earlier research notes cited in the bibliography appear in `inputs/`. Links to supporting files outside that selection are redirected to the copies under `companion/supplement/`. That directory retains the original versions from the companion release. The statement record `inputs/LowerLayers.md` belongs to this paper.

The distributed copies of the two calculation manifests use `python` in place of the workstation-specific interpreter path. The input, stdout and stderr digests are unchanged. The main packet contains the final paper, cited working sources, proofs and evidence. Exploratory drafts and internal review files are preserved separately.
