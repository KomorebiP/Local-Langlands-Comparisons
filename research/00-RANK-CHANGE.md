# A split rank change for local Langlands comparisons at unequal slopes

Start with the [new paper](output/pdf/RankChange.pdf) and [proof and scope guide](closure/Extension.md). They give the assumptions, the two-point recovery theorem and the cases that remain open. This is a research revision for review.

Run the full extension check from this directory with Python 3.12, Lean 4.24.0 and Tectonic available.

~~~text
python -B closure/verify_extension.py --pdf
~~~

The [earlier addendum](START_HERE.md) and the [base paper](README.md) retain their original guides and verification files. Section 7 of the new paper discharges the separate regular level-one hypothesis from the earlier plus construction under its other inputs.
