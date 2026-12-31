# Reciprocal cuts and joint moments of local factors in the local Langlands correspondence for general linear groups

**Komorebi P.** · Preprint · 30 December 2026

[Read the paper](output/pdf/ReciprocalCuts.pdf) · [AMS source](paper/ReciprocalCuts.tex) · [Companion paper](companion/output/pdf/Binary-Local-Factors.pdf) · [Lean proof map](formal/Scope.md) · [Revision record](Revision.md)

Can one choose a single partner for each irreducible Weil representation so that the ordinary local factors agree for every test through half rank? We study this question over nonarchimedean local fields using local representation theory and the geometry of curves over finite fields. Agreement of separate averages can lose the correlations between tests. The joint moments in Theorem 1.2 retain that information.

## A visual route through the proofs

The [illustrated guide](output/pdf/LocalLanglandsFigures.pdf) collects all 21 diagrams in two sequences. Each page poses a question, explains one step and points to its source page. Both papers include a **Guide to the figures** in their PDF bookmarks.

* For the underlying problem start with the reciprocal cut on p. 3 and the four primitive characters on p. 18 of the main paper. The lattice on p. 32 shows the extra factor at the last admissible rank.
* For equal levels follow the change of polarization on p. 43, the surviving terms on p. 55 and the moving grades on p. 64. For the limits of the conclusion see the breakdown of the 291 scalar families on p. 84.
* The companion starts with the matched unit segment on p. 2. Its rank-eight inverse on p. 13 and contact phases on p. 46 illustrate two different ways of separating lifts.

The papers use different indices for binary principal units. The main paper retains terms through degree j in G_j. The companion truncates modulo T^s in G_s, so the same group there has index s = j + 1. The [standalone TeX source of the guide](output/LocalLanglandsFigures.tex) uses the drawings from the two papers.

## Where to start

| Pages | Statement | What to check |
|---|---|---|
| 2–4 | Theorems 1.1–1.4 | Definitions, local inputs and the scope of the comparison |
| 4–20 | Reciprocal cuts and the forward endpoint | The strict cut gives a determinant formula. At equality the joint moment depends on a product of polynomials in a truncated unit group. Comparison of prescribed probes requires identifying their polynomials. |
| 20–34 | Binary induction | For ranks hw + 1 and hw − 1 at Swan w the argument uses the compatible lower system of Theorem 1.3. The h = 1 extension for the plus sign requires extra regular-digit data. |
| 34–67 | Equal levels and the quadratic digit | The common leading character can lower the pair conductor. Sections 12–14 keep track of both the conductor and the sign at the last separation. |
| 67–83 | Higher tests and the longer orbits | For test rank r ≥ 6 and level in (1, 2], Proposition 18.3 extends the specified comparisons on regular line inductions through degree ⌊r/2⌋ to every degree. At rank five and Swan six we also use one cubic. |
| 83–86 | Rank eight at Swan eight | Theorem 1.4 and Corollaries 19.1–19.3 separate the comparison obtained here from the four earlier assumptions. |
| 86–88 | Scope, verification and references | The table through rank fifteen assumes the proposed lower system through seven and lists selected Swan conductors. |

## The 9,324 families

The residue field has order two. Tests have ranks one through four with unrestricted conductor. An inertial family is an orbit under unramified twists. Counts refer to families, not individual representations.

| Leading digit | Count | Source |
|---|---:|---|
| Quadratic | 348 | 60 + 9 + (90 + 18 + 27) + 144 |
| Quartic | 1,035 | 3 × (120 + 225) |
| Degree eight | 7,650 | 30 × 255 |
| Scalar families covered here | 102 | 30 + 1 + 4 + 64 + 3 |
| **Subtotal under the stated local inputs** | **9,135** | Theorem 1.4 and Corollary 19.1 |
| Further scalar families | 189 | 5 + 70 + 16 + 98 at Swan 2, 4, 5 and 6 before twisting |
| **Full conditional comparison** | **9,324** | Corollary 19.3 assumes [four lower comparisons](inputs/LowerLayers.md) |

The first three rows account for 9,033 families. The lower inputs include the cited comparisons through rank three with PP1–PP3, the compatible quartic comparison over the requisite fields, and the local inputs in §§9 and 11 for the 102 scalar families. Proposition 19.4 derives a cubic test from a quartic conductor. The five assignments at Swan two and their quartic comparisons still require verification.

The [companion](companion/README.md) treats the same population. Its §8.2 takes all 291 scalar partners from earlier work. Its final 288 wild families belong to the quadratic row above. Its Corollary 14.5 is also conditional. The two totals overlap completely.

The all-rank construction remains open in this program. A uniform comparison still needs compatible partners across shared levels, larger Euclidean remainders, general residue fields and unrestricted depth. The proof of the 9,324-family statement depends on the earlier comparisons, independently of the counts.

## Reproduce this edition

Extract the complete archive into its own directory. From that directory run the following with Python 3.12, Tectonic and the two pinned Lean toolchains available through elan.

```text
python -B verify_release.py
```

The verifier checks the included SHA-256 inventory, reruns the six main calculations, rebuilds both papers and the illustrated guide in temporary directories and runs each formal project with its own toolchain. Use `--main-bin PATH` and `--companion-bin PATH` to select standalone Lean bin directories. Use `--inventory-only` for a file check alone. With PyMuPDF installed, `--render` additionally compares extracted text and rendered pages with the supplied PDFs. Fonts and tool versions may affect rendering on another system.

| Project | Check | Evidence |
|---|---|---|
| Main paper, Lean 4.24.0 | 18 modules, 202 explicit theorem declarations including private helpers. Kernel replay checks 1,060 constants including generated declarations. | [Proof map](formal/Scope.md) · [Kernel transcript](formal/audit/kernel.log) · [Counts and digests](formal/audit/results.json) |
| Companion, Lean 4.34.1 | 23 modules, audit of 350 public theorems and the accompanying tables. The two projects share the generation module. | [Instructions and scope](companion/publication/README.md) · [Evidence](companion/publication/evidence/build.txt) |

Lean checks finite arguments and implications under explicit hypotheses. The field identifications, type constructions, local analytic identities and geometric arguments require mathematical review. The two audits have different scopes.

The [odd](verification/stdout.txt) and [even](even-verification/stdout.txt) calculations test character sums and cutoffs. The remaining runs check [digit operators and reverse sums](digit-verification.json), [moving and transverse terms](quarter-verification.json), [mixed-characteristic Gauss sums](gauss-verification.json) and [binary probe generation](probe-verification.json). They provide finite checks of the formulas. The count fields evaluate formulas and do not enumerate all local representations.

## Status

This is a preprint prepared with AI assistance in the research, drafting, formalization and internal review. It has not undergone independent human peer review. The [source record](inputs/LowerLayers.md) identifies the earlier assumptions. For a focused mathematical review, we suggest the extension in §11, the grading and field actions in §§13–14, and the compatibility of the four earlier maps in §19.
