# Scope of the bounds in Lean

[Bounds.lean](lean/BinaryLL/Bounds.lean) imports `Std` under Lean 4.34.1. Its declarations in `BinaryLL.Bounds` are integer statements after clearing the denominators of the slopes. They do not assume a bound on the test Swan unless the statement expressly restricts a branch.

* `half_rank_bounds` proves $2w<(n-1)(r-w)$ and $nw<(n-1)r$ from $2r\le n$ and $w<r$. The first is the strict twisting inequality on the Fourier transform of the lower test. The second orders the original slopes. `pair_max` separates the two branches of the Swan maximum. `lower_shifts`, `strict_at_two`, `forward_shift`, `reverse_shift` and `weak_to_strict` prove the integer inequalities used for transport and truncation.
* `adjacent`, `full_rank`, `detector_bound` and `high_digits` cover the arithmetic of slope denominators, proper orbit degrees and the high coefficients.
* `wild_degrees`, `cubic_quadratic`, `single_jump`, `quartic_window`, `quartic_jumps` and `quartic_branches` check the rank and jump arithmetic in [S7q-upper §§3–6](../supplement/S7q-upper.md). The two-jump case uses the ordering, oddness and exclusion of jump three as assumptions, derives the only possible jumps and test Swan, and verifies both strict comparisons. `octic_window` gives the rank-eight test list, including level $7/4$. `odd_descent` proves the divisibility step for a quotient of two-power order.

The ramification descriptions, character and representation theory, valuation estimates for the coefficients, and the twisting theorem are external inputs. These results concern the numerical implications of those inputs.
