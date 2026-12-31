import Std

/-!
Strict Swan and valuation bounds from S7-reciprocity, S7-upper and S7q-upper.
All slope comparisons have denominators cleared. The symbols n, r and w
denote the large rank, the test rank and the Swan conductor of the test.
The lemmas use natural numbers, including w = 0 whenever it is allowed.
-/

set_option autoImplicit false
namespace BinaryLL.Bounds

variable {n r w : Nat}

/-- Strict twist bound after the local Fourier transform, and ordering of
the original breaks. No evenness hypothesis on n is needed here. -/
theorem half_rank_bounds (half : 2 * r ≤ n) (below : w < r) :
    2 * w < (n - 1) * (r - w) ∧ n * w < (n - 1) * r := by
  have gap : 0 < r - w := by omega
  have ha := Nat.le_mul_of_pos_right (n - 1) gap
  have hb := Nat.le_mul_of_pos_right n gap
  rw [Nat.mul_sub] at hb
  rw [Nat.sub_mul n 1 r, Nat.one_mul]
  omega

/-- At and above level one the larger break belongs to the test. -/
theorem upper_order (n2 : 2 ≤ n) (rp : 0 < r) (upper : r ≤ w) :
    (n - 1) * r < n * w := by
  have h := Nat.mul_le_mul_left n upper
  have k := Nat.le_mul_of_pos_left r (show 0 < n by omega)
  rw [Nat.sub_mul, Nat.one_mul]
  omega

/-- Unequal levels and the two explicit branches of the pair Swan maximum. -/
theorem pair_max (half : 2 * r ≤ n) (rp : 0 < r) :
    (n - 1) * r ≠ n * w ∧
    max ((n - 1) * r) (n * w) = if w < r then (n - 1) * r else n * w := by
  by_cases h : w < r
  · have s := (half_rank_bounds half h).2
    rw [ite_eq_left h]
    omega
  · have s := upper_order (by omega : 2 ≤ n) rp (by omega : r ≤ w)
    rw [ite_eq_right h]
    omega

/-- S7-reciprocity §3. The last column at index i is strictly above the
negative half cut. Both forward error terms are strictly above w/r. -/
theorem lower_shifts {i : Nat} (half : 2 * r ≤ n) (below : w < r) (ir : i ≤ r) :
    2 * (i - 1) < n - 1 ∧
    2 * r ≤ n * (r - w) ∧
    r + w < n * (r - w) ∧
    w < (n - 1) * (r - w) := by
  have h := (half_rank_bounds half below).1
  have k := Nat.le_mul_of_pos_right n (show 0 < r - w by omega)
  omega

/-- At level two the strict inequality is already available for every n. -/
theorem strict_at_two (n2 : 2 ≤ n) (rp : 0 < r) (deep : 2 * r ≤ w) :
    2 * ((n - 1) * r) < n * w := by
  have h := Nat.mul_le_mul_left n deep
  rw [Nat.mul_left_comm n 2 r] at h
  rw [Nat.sub_mul, Nat.one_mul]
  have k := Nat.le_mul_of_pos_left r (show 0 < n by omega)
  omega

/-- S7-upper §3. If v ≥ ceil(i w/r), the scaled forward displacement
n v - i(n-1) is at least i, and is above n-1 when w > r. -/
theorem forward_shift {i v : Nat} (n2 : 2 ≤ n) (rp : 0 < r)
    (ip : 0 < i) (upper : r ≤ w) (coeff : i * w ≤ v * r) :
    i ≤ v ∧ i * (n - 1) + i ≤ v * n ∧
    (r < w → i < v ∧ i * (n - 1) + (n - 1) < v * n) := by
  have iv : i ≤ v := by
    apply Classical.byContradiction
    intro no
    have h := Nat.mul_lt_mul_of_pos_right (show v < i by omega) rp
    have k := Nat.mul_le_mul_left i upper
    omega
  have base : i * (n - 1) + i = i * n := by
    rw [← Nat.mul_succ, show (n - 1).succ = n by omega]
  refine ⟨iv, by rw [base]; exact Nat.mul_le_mul_right n iv, ?_⟩
  intro deep
  have ilt : i < v := by
    have h := Nat.mul_lt_mul_of_pos_left deep ip
    by_cases eq : i = v
    · subst v
      omega
    · omega
  have inc := Nat.mul_le_mul_right n (show i + 1 ≤ v by omega)
  rw [Nat.succ_mul] at inc
  omega

/-- With coefficient order at least 1-j, the reverse increment has
shift at least w/r. After pairing with the parameter the shift is strictly
positive for j > 1 and w > r. The monic frame handles j = 1 separately. -/
theorem reverse_shift {j : Nat} (jp : 0 < j) (upper : r ≤ w) :
    (j - 1) * r + w ≤ j * w ∧
    (1 < j → r < w → (j - 1) * r + w < j * w) := by
  have h := Nat.mul_le_mul_left (j - 1) upper
  have base : (j - 1) * w + w = j * w := by
    rw [← Nat.succ_mul, show (j - 1).succ = j by omega]
  constructor
  · omega
  · intro big deep
    have k := Nat.mul_lt_mul_of_pos_left deep (show 0 < j - 1 by omega)
    omega

/-- A lower triangular weak increment at the meeting is strict at the
earlier cut. Here i is its distance below the diagonal, and 2 r v is
the common-denominator multiple of its valuation. -/
theorem weak_to_strict {i v : Nat} (n2 : 2 ≤ n) (rp : 0 < r)
    (upper : r ≤ w) (weak : (2 * i + 1) * w ≤ 2 * r * v) :
    (2 * i + 1) * ((n - 1) * r) < n * (2 * r * v) := by
  have h := Nat.mul_lt_mul_of_pos_left (upper_order n2 rp upper)
    (show 0 < 2 * i + 1 by omega)
  rw [Nat.mul_left_comm (2 * i + 1) n w] at h
  exact Nat.lt_of_lt_of_le h (Nat.mul_le_mul_left n weak)


/-! Rank and jump arithmetic in the dyadic upper comparison. -/

/-- S7q-upper §3. The wild degree is 2^k. The tame stabilizer has degree
t and odd ramification index e dividing t. -/
theorem wild_degrees {k t e : Nat} (tp : 0 < t) (rank : 2 ^ k * t ≤ 7)
    (div : e ∣ t) (odd : e % 2 = 1) :
    2 ^ k = 1 ∨
    (2 ^ k = 2 ∧ t ≤ 3 ∧ (e = 1 ∨ (e = 3 ∧ t = 3))) ∨
    (2 ^ k = 4 ∧ t = 1 ∧ e = 1) := by
  have et := Nat.le_of_dvd tp div
  have kp : k < 3 := by
    apply Classical.byContradiction
    intro h
    have p := Nat.pow_le_pow_right (show 0 < 2 by omega) (show 3 ≤ k by omega)
    have q := Nat.le_mul_of_pos_right (2 ^ k) tp
    omega
  have cases : k = 0 ∨ k = 1 ∨ k = 2 := by omega
  rcases cases with h | h | h <;> subst k <;> simp_all <;> omega

/-- The integral quartic windows in the open slope interval (1,2). -/
theorem quartic_window (lo : 4 < w) (hi : w < 8) :
    w = 5 ∨ w = 6 ∨ w = 7 := by omega

/-- S7q-upper §4. For an imprimitive quadratic above the tame cubic,
all but the two named pairs either transfer below one or satisfy the
strict twisting inequality for every n. -/
theorem cubic_quadratic {j : Nat} (n2 : 2 ≤ n)
    (lo : 6 < w) (hi : w < 12) (jump : 2 * j < w) (odd : j % 2 = 1) :
    j < 3 ∨ (6 ≤ w - j ∧ 6 * (n - 1) < (w - j) * n) ∨
    (j = 3 ∧ (w = 7 ∨ w = 8) ∧ w - j ≤ 5 ∧ (w - j) - j ≤ 2) := by
  by_cases early : j < 3
  · exact Or.inl early
  by_cases late : 6 ≤ w - j
  · have h := Nat.mul_le_mul_right n late
    exact Or.inr (Or.inl ⟨late, by omega⟩)
  · exact Or.inr (Or.inr (by omega))

/-- S7q-upper §6. A unique jump j forces strict twisting if the inducing
line break L is at least 2j and the jump is not below the tame index q. -/
theorem single_jump {q j L : Nat} (n2 : 2 ≤ n) (qp : 0 < q)
    (late : q ≤ j) (line : 2 * j ≤ L) :
    2 * (q * (n - 1)) < L * n := by
  have hn := Nat.mul_lt_mul_of_pos_left (show n - 1 < n by omega) qp
  have h := Nat.mul_le_mul_right n (show 2 * q ≤ L by omega)
  rw [Nat.mul_assoc] at h
  omega

/-- Under the oddness and no-fixed-vector exclusions, two distinct
positive jumps below 3w/4 in the quartic window must be 1 and 5. -/
theorem quartic_jumps {j₁ j₂ : Nat} (lo : 4 < w) (hi : w < 8)
    (ordered : j₁ < j₂) (last : 4 * j₂ < 3 * w)
    (odd₁ : j₁ % 2 = 1) (odd₂ : j₂ % 2 = 1)
    (exclude₁ : j₁ ≠ 3) (exclude₂ : j₂ ≠ 3) :
    w = 7 ∧ j₁ = 1 ∧ j₂ = 5 := by
  omega

/-- Index-change calculations after the tame cubic. In case only the
last jump survives, the restricted large row has break at most 3s.
With both jumps it has break at most 1 + 2(3s-1), where s = (n-1)/n. -/
theorem quartic_branches {j₁ j₂ : Nat} (n2 : 2 ≤ n)
    (lo : 4 < w) (hi : w < 8) (ordered : j₁ < j₂) (last : 4 * j₂ < 3 * w)
    (odd₁ : j₁ % 2 = 1) (odd₂ : j₂ % 2 = 1)
    (exclude₁ : j₁ ≠ 3) (exclude₂ : j₂ ≠ 3) :
    let L₁ := 3 * w - 3 * j₂
    let L₂ := j₁ + 2 * (j₂ - j₁) + (3 * w - 4 * j₂)
    j₁ < 3 ∧ L₁ = 6 ∧ 2 * (3 * (n - 1)) < L₁ * n ∧
    L₂ = 10 ∧ 2 * (n + 2 * (3 * (n - 1) - n)) < L₂ * n := by
  obtain ⟨hw, ha, hb⟩ := quartic_jumps lo hi ordered last odd₁ odd₂ exclude₁ exclude₂
  subst w
  subst j₁
  subst j₂
  dsimp
  omega

/-- The adjacent ranks used in the Swan n−1 layer are coprime. -/
theorem adjacent (np : 0 < n) : Nat.Coprime n (n - 1) := by
  have d := Nat.dvd_sub (Nat.gcd_dvd_left n (n - 1)) (Nat.gcd_dvd_right n (n - 1))
  rw [show n - (n - 1) = 1 by omega] at d
  exact Nat.eq_one_of_dvd_one d

/-- A nonzero constituent at level (n−1)/n with integral Swan and
rank at most n must use all n dimensions. -/
theorem full_rank (np : 0 < n) (rp : 0 < r) (small : r ≤ n)
    (slope : n * w = (n - 1) * r) : r = n := by
  have d := (adjacent np).dvd_of_dvd_mul_left (show n ∣ (n - 1) * r from ⟨w, slope.symm⟩)
  have le := Nat.le_of_dvd rp d
  omega

/-- A proper orbit divisor of the smaller rank lies in the detector range. -/
theorem detector_bound {f : Nat} (proper : f < r) (div : f ∣ r) : 2 * f ≤ r := by
  obtain ⟨k, hk⟩ := div
  have big : 2 ≤ k := by
    by_cases z : k = 0
    · subst k
      simp at hk
      omega
    by_cases u : k = 1
    · subst k
      simp at hk
      omega
    omega
  have h := Nat.mul_le_mul_left f big
  rw [Nat.mul_comm f 2] at h
  omega

/-- S7-upper §4. From the strict cutoff on, a second positive multiple
of the selected index is invisible modulo degree n. -/
theorem high_digits {j : Nat} (high : n - n / 2 ≤ j) (cut : j < n) :
    n ≤ 2 * j ∧ n - 1 - j < n / 2 := by omega

/-- The original rank-eight list above one and up to the strict cutoff.
Both presentations of level 3/2 are included. -/
theorem octic_window (rp : 0 < r) (small : r ≤ 4)
    (lo : r < w) (hi : 4 * w ≤ 7 * r) :
    (r = 2 ∧ w = 3) ∨ (r = 3 ∧ (w = 4 ∨ w = 5)) ∨
      (r = 4 ∧ (w = 5 ∨ w = 6 ∨ w = 7)) := by omega

/-- Odd descent on the order of a quotient. The two divisibility inputs
come from two-power torsion and triviality after an odd degree step. -/
theorem odd_descent {order k degree : Nat} (odd : degree % 2 = 1)
    (two : order ∣ 2 ^ k) (step : order ∣ degree) : order = 1 := by
  have co : Nat.Coprime 2 degree := by
    show Nat.gcd 2 degree = 1
    rw [Nat.gcd_rec, odd, Nat.gcd_one_left]
  have d := Nat.dvd_gcd two step
  rw [(co.pow_left k).gcd_eq_one] at d
  exact Nat.eq_one_of_dvd_one d

end BinaryLL.Bounds

