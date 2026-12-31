import Std

/-!
The local quartic translation calculation in residue characteristic two.
The input to the character criterion is the Fourier translation law. Here
we prove its polynomial, norm and trace calculations and solve the resulting
coefficient equations. No representation-theoretic properties are inferred
from the finite enumerations alone.
-/
set_option autoImplicit false
namespace BinaryLL.Translation
open Lean.Grind
variable {F : Type} [Field F] [IsCharP F 2]

/-- The coefficients of u² through u⁵ in a unit with zero linear term. -/
structure Jet (F : Type) where
  a : F
  b : F
  c : F
  e : F

def product (x y : Jet F) : Jet F :=
  ⟨x.a+y.a, x.b+y.b, x.c+y.c+x.a*y.a,
   x.e+y.e+x.a*y.b+x.b*y.a⟩

def linear (p s : F) : Jet F :=
  ⟨p, p*s, p*(s^2+p), p*s^3⟩

/-- Multiply the proposed quotient by 1+s u+p u².
The constant and linear coefficients remain 1 and s. -/
theorem linear_quotient (p s : F) :
    let q := linear p s
    q.a+p = 0 ∧ q.b+s*q.a = 0 ∧ q.c+s*q.b+p*q.a = 0 ∧
    q.e+s*q.c+p*q.b = 0 := by
  simp only [linear]
  grind

/-- For the cubic probe, clear the denominator (1+d u)³(1+b u³).
Its degree-four and degree-five coefficients are bd and bd².
Multiplication by 1+bd u⁴ cancels both. -/
theorem cubic_quotient (b d : F) :
    b*d+b*d = 0 ∧ b*d^2+d*(b*d) = 0 := by grind

/-- Removing the degree-two and degree-three generators contributes ab. -/
def fifth (x : Jet F) : F := x.e+x.a*x.b

theorem fifth_add (x y : Jet F) : fifth (product x y) = fifth x + fifth y := by
  simp only [fifth, product]
  grind

def normProduct : List (Jet F) → Jet F
  | [] => ⟨0,0,0,0⟩
  | x::xs => product x (normProduct xs)

def exponent (l k : F) (x : Jet F) : F :=
  l*x.a + k*x.b + fifth x

/-- This applies to any list, in particular the list of Frobenius conjugates. -/
theorem norm_exponent (l k : F) (xs : List (Jet F)) :
    exponent l k (normProduct xs) = (xs.map (exponent l k)).sum := by
  induction xs with
  | nil =>
    simp only [normProduct, exponent, fifth, List.map_nil, List.sum_nil]
    grind
  | cons x xs ih =>
    rw [List.map_cons, List.sum_cons, ← ih, normProduct]
    unfold exponent
    rw [fifth_add]
    simp only [product]
    grind

theorem linear_exponent (l k b d : F) :
    exponent l k (linear (b*d) (b+d)) =
      l*(b*d)+k*(d*b^2)+k*(b*d^2)+d*b^4+b*d^4 := by
  simp only [exponent, fifth, linear]
  grind

/-- A trace functional with values embedded in the coefficient field. -/
structure TraceData (F : Type) [Field F] where
  tr : F → F
  add : ∀ x y : F, tr (x+y) = tr x + tr y
  sq : ∀ x : F, tr (x^2) = tr x
  nonzero : ∃ x : F, tr x ≠ 0

theorem trace_pairing (t : TraceData F) (d : F) :
    (∀ b : F, t.tr (b*d) = 0) ↔ d = 0 := by
  constructor
  · intro h
    by_cases h₀ : d = 0
    · exact h₀
    obtain ⟨x, hx⟩ := t.nonzero
    have h₁ : x*d⁻¹*d = x := by
      have := Field.inv_mul_cancel h₀
      grind
    have h₂ := h (x*d⁻¹)
    rw [h₁] at h₂
    exact (hx h₂).elim
  · intro h b
    have h₁ := t.add 0 0
    grind

/-- For odd h the cubic generators alone exclude nonzero translations. -/
theorem odd_obstruction (t : TraceData F) (d : F) (hd : d ≠ 0) :
    ∃ b : F, t.tr (b*d) ≠ 0 := by
  exact Classical.byContradiction fun h =>
    hd ((trace_pairing t d).mp fun b => Classical.byContradiction fun h' => h ⟨b,h'⟩)

/-- r is the square root and s the fourth root of d. -/
def coefficient (l k d r s : F) : F := l*d+k*(r+d^2)+s+d^4

theorem trace_identity (t : TraceData F) (l k b d r s : F)
    (hk : k^2 = k) (hr : r^2 = d) (hs : s^2 = r) :
    t.tr (exponent l k (linear (b*d) (b+d))) =
    t.tr (b * coefficient l k d r s) := by
  have h₁ : t.tr (k*(d*b^2)) = t.tr (k*(r*b)) := by
    rw [← t.sq (k*(r*b))]
    congr 1
    grind
  have h₂ : t.tr (d*b^4) = t.tr (s*b) := by
    rw [← t.sq (s*b), ← t.sq ((s*b)^2)]
    congr 1
    grind
  have h₃ : b * coefficient l k d r s =
      l*(b*d)+k*(r*b)+k*(b*d^2)+s*b+b*d^4 := by
    unfold coefficient
    grind
  rw [linear_exponent, h₃]
  simp only [t.add, h₁, h₂]

def conjugates (x : Jet F) : Nat → List (Jet F)
  | 0 => []
  | n+1 => x :: conjugates ⟨x.a^2,x.b^2,x.c^2,x.e^2⟩ n

def residueTrace (x : F) : Nat → F
  | 0 => 0
  | n+1 => x + residueTrace (x^2) n

theorem norm_trace (l k : F) (hl : l^2 = l) (hk : k^2 = k) (x : Jet F) (n : Nat) :
    exponent l k (normProduct (conjugates x n)) = residueTrace (exponent l k x) n := by
  rw [norm_exponent]
  induction n generalizing x with
  | zero => rfl
  | succ n ih =>
    rw [conjugates, List.map_cons, List.sum_cons, ih, residueTrace]
    have h : exponent l k (Jet.mk (x.a^2) (x.b^2) (x.c^2) (x.e^2)) =
        (exponent l k x)^2 := by
      simp only [exponent, fifth]
      grind
    rw [h]

theorem residue_trace_add (x y : F) (n : Nat) :
    residueTrace (x+y) n = residueTrace x n + residueTrace y n := by
  induction n generalizing x y with
  | zero =>
    simp only [residueTrace]
    grind
  | succ n ih =>
    simp only [residueTrace]
    rw [show (x+y)^2 = x^2+y^2 by grind, ih]
    grind

omit [IsCharP F 2] in
theorem power_twice (x : F) (n : Nat) : x^(n*2) = (x^2)^n := by
  induction n with
  | zero => rw [Nat.zero_mul, Semiring.pow_zero, Semiring.pow_zero]
  | succ n ih => rw [Nat.succ_mul, Semiring.pow_add, ih, Semiring.pow_succ (x^2) n]

theorem trace_shift (x : F) (n : Nat) :
    residueTrace (x^2) n + x = residueTrace x n + x^(2^n : Nat) := by
  induction n generalizing x with
  | zero =>
    simp only [residueTrace, Nat.pow_zero]
    grind
  | succ n ih =>
    simp only [residueTrace]
    have e : x^(2^(n+1) : Nat) = (x^2)^(2^n : Nat) := by
      rw [Nat.pow_succ, power_twice]
    rw [e]
    have := ih (x^2)
    grind

theorem odd_trace_one (n : Nat) :
    residueTrace (1 : F) (2*n+1) = 1 := by
  induction n with
  | zero =>
    simp only [residueTrace]
    grind
  | succ n ih =>
    rw [show 2*(n+1)+1 = 2*n+1+1+1 by omega]
    rw [residueTrace, show (1 : F)^2 = 1 by grind, residueTrace,
        show (1 : F)^2 = 1 by grind, ih]
    grind

/-- Degree 2n+1, so the trace takes one to one. -/
def oddTrace (n : Nat) (cycle : ∀ x : F, x^(2^(2*n+1) : Nat) = x) : TraceData F where
  tr x := residueTrace x (2*n+1)
  add x y := residue_trace_add x y _
  sq x := by
    have h := trace_shift x (2*n+1)
    rw [cycle] at h
    grind
  nonzero := ⟨1, by rw [odd_trace_one]; grind⟩

def equation (l k d : F) : F := l*d^4 + k*(d^2+d^8) + d + d^16

theorem fourth_power (l k d r s : F) (hl : l^2 = l) (hk : k^2 = k)
    (hr : r^2 = d) (hs : s^2 = r) :
    (coefficient l k d r s)^4 = equation l k d := by
  unfold coefficient equation
  grind

/-- For even h the linear generators impose exactly this equation. -/
theorem even_criterion (t : TraceData F) (l k d r s : F)
    (hl : l^2 = l) (hk : k^2 = k) (hr : r^2 = d) (hs : s^2 = r) :
    (∀ b : F, t.tr (exponent l k (linear (b*d) (b+d))) = 0) ↔
      equation l k d = 0 := by
  simp only [trace_identity t l k _ d r s hk hr hs, trace_pairing]
  rw [← fourth_power l k d r s hl hk hr hs]
  grind

theorem zero_lambda (k : F) : equation 0 k 1 = 0 := by
  unfold equation
  grind

theorem degree_three (d : F) (h : d^8 = d) :
    equation 1 0 d = d + d^2 + d^4 := by
  unfold equation
  grind

theorem degree_five (d : F) :
    equation 1 1 d = d + d^2 + d^4 + d^8 + d^16 := by
  unfold equation
  grind

/-- A nonbinary element produces a nonzero trace-zero translation in degree three. -/
theorem cubic_witness (z : F) (hz : z^8 = z) (h₀ : z ≠ 0) (h₁ : z ≠ 1) :
    z + z^2 ≠ 0 ∧ equation 1 0 (z + z^2) = 0 := by
  unfold equation
  grind

/-- A nonbinary element produces a nonzero trace-zero translation in degree five. -/
theorem quintic_witness (z : F) (hz : z^32 = z) (h₀ : z ≠ 0) (h₁ : z ≠ 1) :
    z + z^2 ≠ 0 ∧ equation 1 1 (z + z^2) = 0 := by
  constructor
  · clear hz
    grind
  · clear h₀ h₁
    rw [degree_five]
    grind


theorem square_trace (d : F) (n : Nat) :
    (residueTrace d n)^2 = residueTrace (d^2) n := by
  induction n generalizing d with
  | zero =>
    simp only [residueTrace]
    grind
  | succ n ih =>
    change (d + residueTrace (d^2) n)^2 = d^2 + residueTrace ((d^2)^2) n
    have := ih (d^2)
    grind

/-- Translation by one permutes an enumeration of the entire field. -/
theorem plus_one_permutation (us : List F) (hn : us.Nodup) (ha : ∀ x : F, x ∈ us) :
    (us.map (fun x => x+1)).Perm us := by
  have hn' : (us.map (fun x => x+1)).Nodup := by
    clear ha
    induction us with
    | nil => exact List.nodup_nil
    | cons x us ih =>
      rw [List.nodup_cons] at hn
      rw [List.map_cons, List.nodup_cons]
      refine ⟨?_, ih hn.2⟩
      intro hm
      obtain ⟨y, hy, he⟩ := List.mem_map.mp hm
      exact hn.1 ((show y = x by grind) ▸ hy)
  apply (List.perm_ext_iff_of_nodup hn' hn).mpr
  intro x
  exact ⟨fun _ => ha x, fun _ => List.mem_map.mpr ⟨x+1, ha _, by grind⟩⟩

theorem count_complement {α : Type} (us : List α) (p : α → Bool) :
    us.countP p + us.countP (fun x => !(p x)) = us.length := by
  induction us with
  | nil => rfl
  | cons x us ih =>
    cases hx : p x <;> simp [hx] <;> omega

variable [DecidableEq F]

/-- Exactly half of an odd-degree residue field has zero trace. -/
theorem count_trace_zero (n : Nat) (cycle : ∀ x : F, x^(2^(2*n+1) : Nat) = x)
    (us : List F) (hn : us.Nodup) (ha : ∀ x : F, x ∈ us) :
    2 * (us.filter (fun d => decide (residueTrace d (2*n+1) = 0))).length = us.length := by
  let p : F → Bool := fun d => decide (residueTrace d (2*n+1) = 0)
  have opposite : ∀ x : F, p (x+1) = true ↔ (!p x) = true := by
    intro x
    have hfix : (residueTrace x (2*n+1))^2 = residueTrace x (2*n+1) := by
      rw [square_trace]
      exact (oddTrace n cycle).sq x
    simp [p, residue_trace_add, odd_trace_one]
    grind
  have h₁ := List.Perm.countP_eq p (plus_one_permutation us hn ha)
  rw [List.countP_map] at h₁
  have h₂ : us.countP (p ∘ fun x => x+1) = us.countP (fun x => !(p x)) :=
    List.countP_congr (fun x _ => opposite x)
  change 2 * (us.filter p).length = us.length
  rw [← List.countP_eq_length_filter]
  have := count_complement us p
  omega

/-- Count the translations with d=0 removed. -/
def solutionCount (us : List F) (l k : F) : Nat :=
  ((us.filter fun d => decide (equation l k d = 0)).erase 0).length

theorem count_by_trace (n : Nat) (cycle : ∀ x : F, x^(2^(2*n+1) : Nat) = x)
    (us : List F) (hn : us.Nodup) (ha : ∀ x : F, x ∈ us)
    (l k : F) (he : ∀ d : F, equation l k d = residueTrace d (2*n+1)) :
    solutionCount us l k = us.length / 2 - 1 := by
  unfold solutionCount
  have hm : (0 : F) ∈ us.filter fun d => decide (equation l k d = 0) := by
    exact List.mem_filter.mpr ⟨ha _, _root_.decide_eq_true (by unfold equation; grind)⟩
  rw [List.length_erase_of_mem hm]
  simp only [he]
  have := count_trace_zero n cycle us hn ha
  omega

theorem cubic_count (us : List F) (hn : us.Nodup) (ha : ∀ x : F, x ∈ us)
    (size : us.length = 8) (cycle : ∀ x : F, x^8 = x) :
    solutionCount us 1 0 = 3 := by
  rw [count_by_trace 1 cycle us hn ha 1 0, size]
  · intro d
    rw [degree_three d (cycle d)]
    change _ = residueTrace d 3
    simp only [residueTrace]
    grind

theorem quintic_count (us : List F) (hn : us.Nodup) (ha : ∀ x : F, x ∈ us)
    (size : us.length = 32) (cycle : ∀ x : F, x^32 = x) :
    solutionCount us 1 1 = 15 := by
  rw [count_by_trace 2 cycle us hn ha 1 1, size]
  · intro d
    rw [degree_five]
    change _ = residueTrace d 5
    simp only [residueTrace]
    grind


theorem binary_count (k : F) : solutionCount [0, 1] 0 k = 1 := by
  have h₀ : equation 0 k 0 = 0 := by unfold equation; grind
  have h₁ := zero_lambda k
  simp [solutionCount, h₀, h₁]

omit [DecidableEq F] in
theorem square_preimage (m : Nat) (cycle : ∀ x : F, x^(2^(m+1) : Nat) = x)
    (d : F) : ∃ r : F, r^2 = d := by
  refine ⟨d^(2^m : Nat), ?_⟩
  have h := cycle d
  rw [Nat.pow_succ, Nat.mul_two, Semiring.pow_add] at h
  grind

omit [DecidableEq F] in
/-- Full linear test. For a fixed odd extension, every b passes precisely
when the fourth-power equation holds. The exponent is read directly off
the product of the conjugate quotient units. -/
theorem even_norm_criterion (n : Nat) (cycle : ∀ x : F, x^(2^(2*n+1) : Nat) = x)
    (l k d : F) (hl : l^2 = l) (hk : k^2 = k) :
    (∀ b : F, exponent l k (normProduct
      (conjugates (linear (b*d) (b+d)) (2*n+1))) = 0) ↔
      equation l k d = 0 := by
  obtain ⟨r, hr⟩ := square_preimage (2*n) cycle d
  obtain ⟨s, hs⟩ := square_preimage (2*n) cycle r
  simp only [norm_trace l k hl hk]
  exact even_criterion (oddTrace n cycle) l k d r s hl hk hr hs

/-- The final odd-extension descent uses only the two power identities. -/
theorem odd_descent {G : Type} [CommRing G] (x : G) (n : Nat)
    (sq : x^2 = 1) (odd : x^(2*n+1) = 1) : x = 1 := by
  have even : ∀ m : Nat, x^(2*m) = 1 := by
    intro m
    induction m with
    | zero => rw [Nat.mul_zero, Semiring.pow_zero]
    | succ m ih =>
      rw [Nat.mul_succ, Semiring.pow_add, ih, sq]
      grind
  rw [Semiring.pow_succ, even] at odd
  grind

end BinaryLL.Translation

