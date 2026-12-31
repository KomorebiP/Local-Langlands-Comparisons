import Std

/-!
Two odd inductions. The inputs here are finite integer coordinates, Gram
identities and orbit data. The global and local factor arguments are external.
-/
set_option autoImplicit false
namespace BinaryLL.Odd
variable {ι : Type}
abbrev Vec (ι : Type) := ι → Int

def dot (l : List ι) (v w : Vec ι) : Int :=
  (l.map (fun i => v i * w i)).sum

def partialVec (v : Nat → Vec ι) : Nat → Vec ι
  | 0 => fun _ => 0
  | n + 1 => fun i => partialVec v n i + v n i

theorem dot_add (l : List ι) (a b c : Vec ι) :
    dot l (fun i => a i + b i) c = dot l a c + dot l b c := by
  induction l with
  | nil => simp [dot]
  | cons x l ih =>
    simp only [dot, List.map_cons, List.sum_cons, Int.add_mul] at *
    omega

theorem dot_symm (l : List ι) (a b : Vec ι) : dot l a b = dot l b a := by
  simp [dot, Int.mul_comm]

theorem square_pos (a : Int) (h : a ≠ 0) : 1 ≤ a * a := by
  by_cases hp : 0 < a
  · have := Int.mul_pos hp hp
    omega
  · have ht : 0 < -a := by omega
    have := Int.mul_pos ht ht
    rw [Int.neg_mul_neg] at this
    omega

theorem dot_nonneg (l : List ι) (a : Vec ι) : 0 ≤ dot l a a := by
  induction l with
  | nil => simp [dot]
  | cons x l ih =>
    have h : 0 ≤ a x * a x := by
      by_cases hz : a x = 0
      · simp [hz]
      · have := square_pos (a x) hz
        omega
    change 0 ≤ a x * a x + dot l a a
    omega

theorem coordinate_bound (l : List ι) (a : Vec ι) (i : ι) (hi : i ∈ l) :
    a i * a i ≤ dot l a a := by
  induction l with
  | nil => simp at hi
  | cons x l ih =>
    change a i * a i ≤ a x * a x + dot l a a
    rcases List.mem_cons.mp hi with rfl | hi
    · have := dot_nonneg l a
      omega
    · have h := ih hi
      by_cases hz : a x = 0
      · rw [hz, Int.zero_mul, Int.zero_add]
        exact h
      · have := square_pos (a x) hz
        omega

theorem shared (l : List ι) (v w : Vec ι) (h : dot l v w ≠ 0) :
    ∃ i ∈ l, v i ≠ 0 ∧ w i ≠ 0 := by
  induction l with
  | nil => simp [dot] at h
  | cons x l ih =>
    by_cases hv : v x ≠ 0 ∧ w x ≠ 0
    · exact ⟨x, by simp, hv⟩
    · have hz : v x * w x = 0 := by
        by_cases h₁ : v x = 0
        · simp [h₁]
        · have h₂ : w x = 0 := by
            exact Classical.byContradiction (fun hn => hv ⟨h₁, hn⟩)
          simp [h₂]
      change v x * w x + dot l v w ≠ 0 at h
      rw [hz, Int.zero_add] at h
      obtain ⟨i, hi, hh⟩ := ih h
      exact ⟨i, List.mem_cons_of_mem x hi, hh⟩

theorem orthogonal_prefix (l : List ι) (v : Nat → Vec ι) (n : Nat)
    (h : ∀ j k, j < k → k < n → dot l (v j) (v k) = 0)
    (diag : ∀ j, j < n → dot l (v j) (v j) = 5) :
    dot l (partialVec v n) (partialVec v n) = 5 * (n : Int) := by
  have zero : ∀ w : Vec ι, dot l (partialVec v 0) w = 0 := by
    intro w
    clear h diag
    induction l with
    | nil => rfl
    | cons x l ih =>
      change partialVec v 0 x * w x + dot l (partialVec v 0) w = 0
      rw [ih]
      simp [partialVec]
  have step : ∀ j k, j ≤ k → k < n → dot l (partialVec v j) (v k) = 0 := by
    intro j k hj hk
    induction j with
    | zero => exact zero _
    | succ j ih =>
      rw [partialVec, dot_add, ih (by omega), h j k (by omega) hk]
      rfl
  suffices ∀ j, j ≤ n → dot l (partialVec v j) (partialVec v j) = 5 * (j : Int) from
    this n (Nat.le_refl n)
  intro j hj
  induction j with
  | zero => rw [zero]; rfl
  | succ j ih =>
    rw [partialVec, dot_add, dot_symm l (partialVec v j), dot_add,
        dot_symm l (v j) (fun i => partialVec v j i + v j i), dot_add, ih (by omega), diag j hj,
        dot_symm l (v j) (partialVec v j), step j j (by omega) hj]
    omega


/-- A coordinate fixed on the seven shifts must vanish, even for signed input. -/
theorem no_fixed_seven (l : List ι) (v : Nat → Vec ι)
    (h : ∀ j k, j < k → k < 7 → dot l (v j) (v k) = 0)
    (diag : ∀ j, j < 7 → dot l (v j) (v j) = 5)
    (i : ι) (hi : i ∈ l) (c : Int) (hc : ∀ j, j < 7 → v j i = c) : c = 0 := by
  have hb := coordinate_bound l (partialVec v 7) i hi
  have hv : ∀ n, n ≤ 7 → partialVec v n i = (n : Int) * c := by
    intro n hn
    induction n with
    | zero => simp [partialVec]
    | succ n ih =>
      change partialVec v n i + v n i = _
      rw [ih (by omega), hc n hn]
      simp [Int.add_mul]
  rw [orthogonal_prefix l v 7 h diag, hv 7 (by decide)] at hb
  by_cases hz : c = 0
  · exact hz
  have hp := square_pos c hz
  change 7 * c * (7 * c) ≤ 35 at hb
  rw [show (7 : Int) * c * (7 * c) = 49 * (c*c) by grind] at hb
  omega


theorem constant_dot (orbit : List ι) (v : Vec ι) (c : Int)
    (hc : ∀ i ∈ orbit, v i = c) :
    dot orbit v v = (orbit.length : Int) * (c * c) := by
  induction orbit with
  | nil => simp [dot]
  | cons x l ih =>
    change v x * v x + dot l v v = _
    rw [hc x (by simp), ih (fun y hy => hc y (by simp [hy]))]
    simp [Int.add_mul, Int.add_comm]

/-- Put the free orbit first and all other coordinates in rest. -/
theorem saturate (orbit rest : List ι) (v : Vec ι) (c : Int)
    (hc : ∀ i ∈ orbit, v i = c) (hne : c ≠ 0)
    (hn : 0 < orbit.length)
    (norm : dot (orbit ++ rest) v v = (orbit.length : Int)) :
    c * c = 1 ∧ ∀ j ∈ rest, v j = 0 := by
  have add : dot (orbit ++ rest) v v = dot orbit v v + dot rest v v := by
    simp [dot, List.sum_append]
  rw [add, constant_dot orbit v c hc] at norm
  have hn' : (0 : Int) < orbit.length := by omega
  have h₀ := dot_nonneg rest v
  have h₁ := square_pos c hne
  have he : c * c = 1 := by
    by_cases h : c * c = 1
    · exact h
    have := Int.mul_le_mul_of_nonneg_left (show 2 ≤ c * c by omega)
      (show (0 : Int) ≤ orbit.length by omega)
    omega
  rw [he, Int.mul_one] at norm
  refine ⟨he, ?_⟩
  intro j hj
  have hb := coordinate_bound rest v j hj
  by_cases hz : v j = 0
  · exact hz
  have := square_pos (v j) hz
  omega

theorem positive_rank (r t c : Int) (hr : 0 < r) (ht : 0 < t)
    (h : c * c = 1) (rank : c * t = r) : c = 1 ∧ t = r := by
  have hp : 0 < c := by
    by_cases hp : 0 < c
    · exact hp
    have := Int.mul_le_mul_of_nonneg_right (show c ≤ 0 by omega) (show 0 ≤ t by omega)
    rw [Int.zero_mul] at this
    omega
  have := Int.mul_le_mul_of_nonneg_right (show 1 ≤ c by omega) (show 0 ≤ c by omega)
  rw [Int.one_mul] at this
  have hi : c = 1 := by omega
  rw [hi, Int.one_mul] at rank
  exact ⟨hi, rank⟩

/-- We use only associativity, a right identity, and cancellation at the 49th power. -/
def power {G : Type} [Mul G] [One G] (x : G) : Nat → G
  | 0 => 1
  | n + 1 => power x n * x

theorem power_add {G : Type} [Mul G] [One G]
    (assoc : ∀ a b c : G, (a * b) * c = a * (b * c))
    (unit : ∀ a : G, a * 1 = a) (x : G) (m n : Nat) :
    power x (m + n) = power x m * power x n := by
  induction n with
  | zero => simp [power, unit]
  | succ n ih => rw [← Nat.add_assoc, power, ih, assoc]; rfl

theorem recover_factor {G : Type} [Mul G] [One G]
    (assoc : ∀ a b c : G, (a * b) * c = a * (b * c))
    (unit : ∀ a : G, a * 1 = a) (x y : G)
    (cancel : ∀ a b : G, power x 49 * a = power x 49 * b → a = b)
    (h₅ : power x 25 = power y 25) (h₇ : power x 49 = power y 49) : x = y := by
  have eq : power x (25+25) = power y (25+25) := by
    rw [power_add assoc unit, power_add assoc unit y, h₅]
  change power x 49 * x = power y 49 * y at eq
  rw [← h₇] at eq
  exact cancel _ _ eq

theorem odd_products :
    (List.range 5).sum % 5 = 0 ∧ (List.range 7).sum % 7 = 0 ∧
    2 * 25 = 49 + 1 ∧ 3 * 5 = 2 * 7 + 1 ∧ 34 * 270 = 9180 := by decide

end BinaryLL.Odd

