import Std

/-!
# Rank and filtration inequalities for the two binary families

All rational comparisons are expressed after clearing strictly positive
denominators. The row has rank n and Swan conductor s. A test has rank r
and Swan conductor v. Coefficient bounds use a ceiling for the forward
unit and a floor for the reverse unit. These lemmas prove the arithmetic
of the cuts. They take no local correspondence or factor comparison as input.
-/

namespace Komorebi.ArithmeticCuts

/-- Ceiling of a quotient at a positive denominator. -/
def ceilRatio (x y : Nat) : Nat := (x + y - 1) / y

theorem ceilRatio_le {x y z : Nat} (hy : 0 < y) :
    ceilRatio x y ≤ z ↔ x ≤ z * y := by
  unfold ceilRatio
  rw [Nat.div_le_iff_le_mul hy]
  omega

theorem ceilRatio_bound (x : Nat) {y : Nat} (hy : 0 < y) :
    x ≤ ceilRatio x y * y := (ceilRatio_le hy).mp (Nat.le_refl _)

/-- No fraction v/r below 1/h reaches s/(hs+1) at a smaller denominator. -/
theorem plus_no_intermediate {n h s r v : Nat}
    (hn : n = h*s + 1) (hr : r < n) (hv : h*v < r) :
    v*n < s*r := by
  have hv' : v < s := Nat.lt_of_mul_lt_mul_left (a := h) (by omega)
  have hb := Nat.mul_le_mul_left s (show h*v+1 ≤ r by omega)
  have he : v*n+s = s*(h*v+1)+v := by rw [hn]; grind
  omega

/-- No fraction v/r above 1/h is at most s/(hs-1) at a smaller denominator. -/
theorem minus_no_intermediate {n h s r v : Nat}
    (hn : n+1 = h*s) (hr : r < n) (hv : r < h*v) :
    s*r < v*n := by
  have hb := Nat.mul_le_mul_left n (show r+1 ≤ h*v by omega)
  apply Nat.lt_of_mul_lt_mul_left (a := h)
  rw [← Nat.mul_assoc h s r, ← hn, ← Nat.mul_assoc h v n, Nat.mul_comm (h*v) n, Nat.add_mul, Nat.one_mul]
  grind

/-- The plus family's strict inequality 2v < s(r-hv). -/
theorem plus_strict {n h s r v : Nat}
    (hn : n = h*s + 1) (hr : 2*r ≤ n) (hv : h*v < r) :
    2*v < s ∧ 2*v < s*(r-h*v) := by
  have hv' : 2*v < s := by
    apply Nat.lt_of_mul_lt_mul_left (a := h)
    rw [Nat.mul_left_comm h 2 v]
    omega
  exact ⟨hv', Nat.lt_of_lt_of_le hv'
    (Nat.le_mul_of_pos_right s (by omega : 0 < r-h*v))⟩

/-- The minus family's large-defect case. -/
theorem minus_defect_ge_two {n h s r v c : Nat}
    (hn : n+1 = h*s) (hn3 : 3 ≤ n) (hr : 2*r ≤ n)
    (hc : h*v = r+c) (hc2 : 2 ≤ c) :
    2*v < s*c := by
  have hj := Nat.mul_le_mul_right (c-1) hn3
  have lc : c-1+1 = c := by omega
  have he : (n+1)*c = n*(c-1) + n + c := by
    calc
      _ = n*c + c := by grind
      _ = n*(c-1+1)+c := by rw [lc]
      _ = _ := by grind
  apply Nat.lt_of_mul_lt_mul_left (a := h)
  rw [← Nat.mul_assoc h s c, ← hn, he, Nat.mul_left_comm h 2 v, hc]
  omega

/-- A half-rank test with c=hv-r positive has 2v ≤ sc.
Equality occurs precisely at s=2v and r=hv-1. It forces 2r+1=n. -/
theorem minus_endpoint {n h s r v c : Nat}
    (hh : 2 ≤ h) (hs : 2 ≤ s) (hn : n+1 = h*s)
    (hr : 2*r ≤ n) (hc : h*v = r+c) (hc1 : 0 < c) :
    2*v ≤ s*c ∧ (2*v = s*c ↔ c=1 ∧ s=2*v ∧ 2*r+1=n) := by
  by_cases h1 : c=1
  · subst c
    rw [Nat.mul_one]
    have ht : 2*v ≤ s := by
      apply Nat.le_of_not_lt
      intro hlt
      have ha := Nat.mul_le_mul_left h (show s+1 ≤ 2*v by omega)
      rw [Nat.mul_add, Nat.mul_one, Nat.mul_left_comm h 2 v] at ha
      omega
    refine ⟨ht, ?_⟩
    constructor
    · intro he
      rw [← he, Nat.mul_left_comm h 2 v] at hn
      omega
    · omega
  · have h3 : 3 ≤ n := by
      have hz := Nat.mul_le_mul hh hs
      omega
    have hd := minus_defect_ge_two hn h3 hr hc (by omega)
    omega

/-- Comparison against the deeper level in the reverse translation.
The exact equality, including its rank, is retained separately. -/
theorem minus_reverse_shift {n h s r v c : Nat}
    (hh : 2 ≤ h) (hs : 2 ≤ s) (hn : n+1 = h*s)
    (hr : 2*r ≤ n) (hc : h*v = r+c) (hc1 : 0 < c) :
    v ≤ s*c-v ∧ (s*c-v = v ↔ c=1 ∧ s=2*v ∧ 2*r+1=n) := by
  obtain ⟨hle, hiff⟩ := minus_endpoint hh hs hn hr hc hc1
  omega

/-- For j=hi+c with 1≤c≤h, the floor at a shallower level is at most i. -/
theorem shallow_floor {j h i c r v : Nat} (hr : 0 < r) (hv : h*v < r)
    (hj : j=h*i+c) (hc : c ≤ h) :
    j*v / r ≤ i := by
  have h1 : j ≤ (i+1)*h := by grind
  have h2 := Nat.mul_le_mul_right v h1
  rw [Nat.mul_assoc] at h2
  have h3 := Nat.mul_lt_mul_of_pos_left hv (show 0 < i+1 by omega)
  have h4 := (Nat.div_lt_iff_lt_mul hr).mpr (Nat.lt_of_le_of_lt h2 h3)
  omega

/-- The plus reverse translation is strict above half the row level.
Only the congruence class c=1 can survive at full level. -/
theorem plus_reverse_shift {n h s r v j i c : Nat}
    (hn : n=h*s+1) (hr : 2*r ≤ n) (hr0 : 0 < r)
    (hv : h*v < r) (hj : j=h*i+c) (hjr : j ≤ r)
    (hc : 1 ≤ c) (hch : c ≤ h) :
    2*(n*(j*v/r))+s < 2*(j*s) ∧
      (n*(j*v/r)+s < j*s ∨ c=1) := by
  have hf := Nat.mul_le_mul_left n (shallow_floor hr0 hv hj hch)
  have hi : 2*i < s := by
    apply Nat.lt_of_mul_lt_mul_left (a := h)
    rw [Nat.mul_left_comm h 2 i]
    omega
  have he : j*s+i = n*i+c*s := by rw [hn, hj]; grind
  have hs1 := Nat.le_mul_of_pos_left s hc
  constructor
  · omega
  · by_cases h1 : c=1
    · exact Or.inr h1
    · have h2 := Nat.mul_le_mul_right s (show 2≤c by omega)
      omega




/-- For j=hi-b, 1≤b≤h, at a deeper level, the minimum possible
coefficient valuation is i. It is attained just when i c ≤ b v. -/
theorem deep_ceiling {j h i b r v c : Nat} (hr : 0 < r) (hjr : 0 < j)
    (hc : h*v = r+c) (hc0 : 0 < c) (hj : j+b=h*i) (hbh : b≤h) :
    i ≤ ceilRatio (j*v) r ∧ (ceilRatio (j*v) r = i ↔ i*c ≤ b*v) := by
  let k := ceilRatio (j*v) r
  have hk : j*v ≤ k*r := ceilRatio_bound _ hr
  have he : j*v+b*v = i*r+i*c := by
    rw [← Nat.add_mul, hj, Nat.mul_comm h i, Nat.mul_assoc, hc, Nat.mul_add]
  have hi : i ≤ k := by
    apply Nat.le_of_not_lt
    intro bad
    have hjk : h*k ≤ j := by
      have ha := Nat.mul_le_mul_left h (show k+1 ≤ i by omega)
      rw [Nat.mul_succ] at ha
      omega
    have ht := Nat.mul_lt_mul_of_pos_left (show r < h*v by omega) hjr
    have hb := Nat.mul_le_mul_left h hk
    have hd := Nat.mul_le_mul_right r hjk
    rw [Nat.mul_left_comm j h v] at ht
    rw [← Nat.mul_assoc h k r] at hb
    omega
  refine ⟨hi, ?_⟩
  have hu : k ≤ i ↔ j*v ≤ i*r := ceilRatio_le hr
  change k=i ↔ _
  omega

/-- For the minus family a coefficient of index j=hi-b can contribute
only at b=1. Within that class the exact cutoff is i≤floor(v/c).
The final equality encodes the shift s-i without truncated subtraction. -/
theorem minus_forward_visible {n h s r v c j i b : Nat}
    (hh : 2 ≤ h) (hs : 2 ≤ s) (hn : n+1 = h*s)
    (hr : 2*r ≤ n) (hc : h*v = r+c) (hc1 : 0 < c)
    (hj0 : 0 < j) (hjr : j≤r) (hj : j+b=h*i)
    (hb : 1 ≤ b) (hbh : b≤h) :
    let k := ceilRatio (j*v) r
    (k*n ≤ j*s+s ↔ b=1 ∧ i≤v/c) ∧
    (k*n ≤ j*s+s → k*n+i = j*s+s) := by
  let k := ceilRatio (j*v) r
  obtain ⟨hk, heq⟩ := deep_ceiling (show 0<r by omega) hj0 hc hc1 hj hbh
  change i ≤ k at hk
  change k=i ↔ _ at heq
  have hn2 := Nat.mul_le_mul_left h hs
  rw [Nat.mul_comm h 2] at hn2
  have hi : i < s := by
    apply Nat.lt_of_mul_lt_mul_left (a := h)
    omega
  have hns := Nat.mul_le_mul_right s hh
  have he : i*n+i = j*s+b*s := by
    rw [← Nat.mul_succ, Nat.succ_eq_add_one, hn, ← Nat.mul_assoc, Nat.mul_comm i h, ← hj, Nat.add_mul]
  have hb1 := Nat.le_mul_of_pos_left s hb
  have hkmin := Nat.mul_le_mul_right n hk
  have step : k*n ≤ j*s+s → b=1 ∧ k=i := by
    intro hlow
    have hbEq : b=1 := by
      by_cases hbEq : b=1
      · exact hbEq
      · have hb2 := Nat.mul_le_mul_right s (show 2≤b by omega)
        omega
    refine ⟨hbEq, ?_⟩
    by_cases hik : k=i
    · exact hik
    · have hin := Nat.mul_le_mul_right n (show i+1≤k by omega)
      rw [Nat.succ_mul] at hin
      omega
  change (k*n ≤ j*s+s ↔ b=1 ∧ i≤v/c) ∧ (k*n ≤ j*s+s → k*n+i = j*s+s)
  constructor
  · constructor
    · intro hlow
      obtain ⟨hbEq, hkEq⟩ := step hlow
      have hl := heq.mp hkEq
      rw [hbEq, Nat.one_mul] at hl
      exact ⟨hbEq, (Nat.le_div_iff_mul_le hc1).mpr hl⟩
    · rintro ⟨hbEq,hic⟩
      have hl := (Nat.le_div_iff_mul_le hc1).mp hic
      have hkEq := heq.mpr (by rw [hbEq, Nat.one_mul]; exact hl)
      rw [hkEq]
      rw [hbEq, Nat.one_mul] at he
      omega
  · intro hlow
    obtain ⟨hbEq, hkEq⟩ := step hlow
    rw [hkEq, he, hbEq, Nat.one_mul]

/-- A visible digit lands at half depth exactly for the single endpoint
test and the digit i=v. -/
theorem minus_middle_digit {n h s r v c i : Nat}
    (hh : 2 ≤ h) (hs : 2 ≤ s) (hn : n+1 = h*s)
    (hr : 2*r ≤ n) (hc : h*v = r+c) (hc1 : 0 < c)
    (hi : i ≤ v/c) :
    2*i ≤ s ∧ (2*i=s ↔ c=1 ∧ s=2*v ∧ 2*r+1=n ∧ i=v) := by
  obtain ⟨hle,hiff⟩ := minus_endpoint hh hs hn hr hc hc1
  have hd := (Nat.le_div_iff_mul_le hc1).mp hi
  have he : 2*i*c ≤ 2*v := by rw [Nat.mul_assoc]; omega
  have hu := Nat.le_of_mul_le_mul_right (Nat.le_trans he hle) hc1
  refine ⟨hu, ?_⟩
  constructor
  · intro hmid
    rw [hmid] at he
    omega
  · omega

/-- Every retained digit is realized by an available positive index hi−1. -/
theorem minus_digit_index {h r v c i : Nat}
    (hh : 2 ≤ h) (hc : h*v=r+c) (hc1 : 0<c)
    (hi : 1≤i) (hic : i≤v/c) :
    1 ≤ h*i-1 ∧ h*i-1 ≤ r ∧ h*i-1+1=h*i := by
  have hi2 := Nat.le_mul_of_pos_right h hi
  have ha := Nat.mul_le_mul_left h ((Nat.le_div_iff_mul_le hc1).mp hic)
  rw [← Nat.mul_assoc, hc] at ha
  have hb := Nat.le_mul_of_pos_right (h*i-1) hc1
  rw [Nat.sub_mul, Nat.one_mul] at hb
  omega

/-- The two reciprocal-cut estimates for b=s/n < 1/h < y=v/r.
At every positive forward index i we have ceil(iy)>(i+1)b. -/
theorem reciprocal_forward {h s n v r i : Nat}
    (hr : 0<r) (hi : 0<i) (hb : h*s<n) (hy : r<h*v) :
    (i+1)*s < ceilRatio (i*v) r * n := by
  let k := ceilRatio (i*v) r
  have ha := Nat.mul_lt_mul_of_pos_left hy hi
  rw [Nat.mul_left_comm i h v] at ha
  have hc : i*v≤k*r := ceilRatio_bound _ hr
  have hd := Nat.mul_le_mul_left h hc
  rw [← Nat.mul_assoc h k r] at hd
  have hei := Nat.lt_of_mul_lt_mul_right (Nat.lt_of_lt_of_le ha hd)
  have hk : 0<k := by
    by_cases hz : k=0
    · rw [hz, Nat.mul_zero] at hei
      omega
    · omega
  have hf := Nat.mul_le_mul_right s (show i+1 ≤ h*k by omega)
  rw [Nat.mul_comm h k, Nat.mul_assoc k h s] at hf
  exact Nat.lt_of_le_of_lt hf (Nat.mul_lt_mul_of_pos_left hb hk)

/-- Reverse reciprocal cut, at j≥2 one has floor(jb)<(j-1)y. -/
theorem reciprocal_reverse {h s n v r j : Nat}
    (hj : 2≤j) (hb : h*s<n) (hy : r<h*v) :
    j*s/n*r < (j-1)*v := by
  let k := j*s/n
  have ha := Nat.mul_lt_mul_of_pos_left hb (show 0<j by omega)
  rw [Nat.mul_comm j n, Nat.mul_left_comm j h s] at ha
  have hc : n*k ≤ j*s := Nat.mul_div_le _ _
  have hd := Nat.mul_le_mul_left h hc
  rw [Nat.mul_left_comm h n k] at hd
  have hej := Nat.lt_of_mul_lt_mul_left (Nat.lt_of_le_of_lt hd ha)
  have hf := Nat.mul_le_mul_right v (show h*k ≤ j-1 by omega)
  rw [Nat.mul_comm h k, Nat.mul_assoc k h v] at hf
  by_cases hk : 0<k
  · exact Nat.lt_of_lt_of_le (Nat.mul_lt_mul_of_pos_left hy hk) hf
  · have hv : 0<v := by
      by_cases hz : v=0
      · rw [hz, Nat.mul_zero] at hy
        omega
      · omega
    change k*r < _
    rw [Nat.eq_zero_of_le_zero (Nat.le_of_not_lt hk), Nat.zero_mul]
    exact Nat.mul_pos (by omega) hv

/-- Clearing the valuation denominator in the plus forward translation:
the monic contribution s-nv/r is strictly deeper than v/r. -/
theorem plus_forward_shift {n h s r v : Nat}
    (hn : n=h*s+1) (hr : 2*r≤n) (hv : h*v<r) :
    n*v+v < s*r := by
  have hlt := (plus_strict hn hr hv).1
  have hle := Nat.mul_le_mul_left s (show h*v+1≤r by omega)
  have he : s*(h*v+1)+v = n*v+s := by rw [hn]; grind
  omega

/-- Both decompositions of the positive coefficient indices used above
are exhaustive, including multiples of the period. -/
theorem index_decompositions {h j : Nat} (hh : 0<h) (hj : 0<j) :
    (∃ i c : Nat, j=h*i+c ∧ 1≤c ∧ c≤h) ∧
    (∃ i b : Nat, j+b=h*i ∧ 1≤b ∧ b≤h) := by
  have hp := Nat.div_add_mod (j-1) h
  have hq := Nat.mod_lt (j-1) hh
  have hm := Nat.div_add_mod j h
  have hn := Nat.mod_lt j hh
  constructor
  · refine ⟨(j-1)/h, (j-1)%h+1, ?_⟩
    omega
  · refine ⟨j/h+1, h-j%h, ?_⟩
    rw [Nat.mul_succ]
    omega

/-- The exact half-level criterion in terms of a coefficient index,
with the quotient digit i and remainder b existentially eliminated. -/
theorem minus_exact_cut {n h s r v c j : Nat}
    (hh : 2 ≤ h) (hs : 2 ≤ s) (hn : n+1=h*s)
    (hr : 2*r≤n) (hc : h*v=r+c) (hc1 : 0<c)
    (hj : 0<j) (hjr : j≤r) :
    let k := ceilRatio (j*v) r
    2*(j*s)+s ≤ 2*(k*n) ∧
      (2*(j*s)+s = 2*(k*n) ↔ c=1 ∧ s=2*v ∧ 2*r+1=n ∧ j=r) := by
  obtain ⟨i,b,hib,hb,hbh⟩ := (index_decompositions (by omega : 0<h) hj).2
  obtain ⟨hvis,hshift⟩ := minus_forward_visible hh hs hn hr hc hc1 hj hjr hib hb hbh
  let k := ceilRatio (j*v) r
  change (k*n ≤ j*s+s ↔ _) at hvis
  change (k*n ≤ j*s+s → k*n+i=j*s+s) at hshift
  change 2*(j*s)+s ≤ 2*(k*n) ∧ (2*(j*s)+s = 2*(k*n) ↔ _)
  have rankEq : c=1 → j=r → b=1 ∧ i=v := by
    intro hcEq hjEq
    have hmul : h*i ≤ h*v+h-1 := by omega
    have hiv : i ≤ v := by
      apply Nat.le_of_not_lt
      intro bad
      have ht := Nat.mul_le_mul_left h (show v+1 ≤ i by omega)
      rw [Nat.mul_succ] at ht
      omega
    have hvile := Nat.mul_le_mul_left h hiv
    have he : h*i=h*v := by omega
    exact ⟨by omega, Nat.eq_of_mul_eq_mul_left (by omega) he⟩
  by_cases hl : k*n≤j*s+s
  · obtain ⟨hb1,hij⟩ := hvis.mp hl
    have he := hshift hl
    obtain ⟨hi,hiff⟩ := minus_middle_digit hh hs hn hr hc hc1 hij
    have heq : c=1 → (j=r ↔ i=v) := by
      intro hh1
      constructor
      · exact fun h => (rankEq hh1 h).2
      · intro h
        rw [h] at hib
        omega
    omega
  · have hnot : ¬(c=1 ∧ s=2*v ∧ 2*r+1=n ∧ j=r) := by
      rintro ⟨hcEq,_,_,hjEq⟩
      obtain ⟨hb1,hiv⟩ := rankEq hcEq hjEq
      apply hl
      apply hvis.mpr
      exact ⟨hb1, by rw [hcEq, hiv, Nat.div_one]; exact Nat.le_refl _⟩
    omega

end Komorebi.ArithmeticCuts

#print axioms Komorebi.ArithmeticCuts.ceilRatio_le
#print axioms Komorebi.ArithmeticCuts.ceilRatio_bound
#print axioms Komorebi.ArithmeticCuts.plus_no_intermediate
#print axioms Komorebi.ArithmeticCuts.minus_no_intermediate
#print axioms Komorebi.ArithmeticCuts.plus_strict
#print axioms Komorebi.ArithmeticCuts.minus_defect_ge_two
#print axioms Komorebi.ArithmeticCuts.minus_endpoint
#print axioms Komorebi.ArithmeticCuts.minus_reverse_shift
#print axioms Komorebi.ArithmeticCuts.shallow_floor
#print axioms Komorebi.ArithmeticCuts.plus_reverse_shift
#print axioms Komorebi.ArithmeticCuts.deep_ceiling
#print axioms Komorebi.ArithmeticCuts.minus_forward_visible
#print axioms Komorebi.ArithmeticCuts.minus_middle_digit
#print axioms Komorebi.ArithmeticCuts.minus_digit_index
#print axioms Komorebi.ArithmeticCuts.reciprocal_forward
#print axioms Komorebi.ArithmeticCuts.reciprocal_reverse

#print axioms Komorebi.ArithmeticCuts.plus_forward_shift
#print axioms Komorebi.ArithmeticCuts.index_decompositions
#print axioms Komorebi.ArithmeticCuts.minus_exact_cut

