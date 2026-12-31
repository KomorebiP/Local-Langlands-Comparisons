# Scope of the finite Tate comparison in Lean

The file [Twists.lean](lean/BinaryLL/Twists.lean) uses Lean 4.34.1 and `Std`. All the following declarations are in `BinaryLL.Twists`. They formalize the finite algebra in [S7q-twists §§4–5](../supplement/S7q-twists.md).

* `cutoffs` and `norm_precision` prove the conductor arithmetic, including the high-half inequality and the precision after multiplication by a positive power of the scaling factor.
* `extra_digit` proves the polynomial comparison from the truncated ring and module operations. The input is an expanded polynomial in which every monomial contains a matched prime-module factor. The proof works for arbitrary commutative rings.
* `translation_perm` derives a permutation from the inverse translation laws on a complete enumeration without repeats. `orthogonality` reindexes the sum and proves that a nontrivial translation eigenvalue forces vanishing.
* `Chart.selected` proves existence and uniqueness of a stationary class when the denominator is nonzero. `Chart.stationary` evaluates the full sum at that class using the preceding vanishing.
* `tate_cross` proves the cross product identity even if a denominator vanishes. `tate_ratio` proves equality with the common exterior factor when both denominators are nonzero.

For the local application the chart coordinates are the residue classes of units modulo $U^r$, the lifts through $U^r/U^l$, and the high increments through $U^l/U^{c+1}$. The coefficient type has the standard Lean `Grind.Field` interface. The charts assume the same high inverse character, a separating high additive pairing and the two translation laws. In the case $b\le j$ the low weight must be the same constant across the selected class on both sides. In the case $j<b$ the two relative phases of increments and the low weight must match there. The base phases can differ. No equality of full integrands, full sums or roots is assumed.

The local-field realizations of the coordinates, the pairing and the increment identities, the polynomial expansion for the specific trace and norm, Deligne's tower comparison, induction and the Tate formula are mathematical inputs outside this file. The file by itself establishes no local Langlands correspondence.
