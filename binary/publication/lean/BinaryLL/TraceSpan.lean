import Std

/-!
Separation by the linear, cubic and quintic moments in characteristic two.
The scalar-valued trace is represented inside the field. We use only that
it is additive, invariant under squaring, and nonzero. The field is given
by a duplicate-free complete list, with more than sixteen entries.
-/

set_option autoImplicit false
namespace BinaryLL.TraceSpan
open Lean.Grind

variable {F : Type} [Field F]

/-- Low coefficients first, evaluated by Horner's rule. -/
def eval : List F → F → F
  | [], _ => 0
  | a :: p, x => a + x * eval p x

/-- Synthetic division of X·p(X) − y·p(y) by X − y. -/
def residual (y : F) : List F → List F
  | [] => []
  | a :: p => eval (a :: p) y :: residual y p

theorem residual_length (y : F) (p : List F) :
    (residual y p).length = p.length := by
  induction p with
  | nil => rfl
  | cons a p ih => simp only [residual, List.length_cons, ih]

theorem difference (x y : F) (p : List F) :
    x * eval p x - y * eval p y = (x - y) * eval (residual y p) x := by
  induction p with
  | nil => simp only [eval, residual]; grind
  | cons a p ih =>
    simp only [residual, eval]
    grind

theorem residual_zero (y : F) (p : List F)
    (zero : ∀ a ∈ residual y p, a = 0) :
    eval p y = 0 ∧ ∀ a ∈ p, a = 0 := by
  induction p with
  | nil => exact ⟨rfl, by simp⟩
  | cons a p ih =>
    have head : eval (a :: p) y = 0 := zero _ (by simp [residual])
    obtain ⟨at_y, tail⟩ := ih (fun z hz => zero z (by simp only [residual]; exact List.mem_cons_of_mem _ hz))
    refine ⟨head, ?_⟩
    intro z hz
    rcases List.mem_cons.mp hz with eq | he
    · rw [eval, at_y, Semiring.mul_zero, Semiring.add_zero] at head
      exact eq.trans head
    · exact tail z he

/-- A polynomial vanishing on at least as many distinct points as its
coefficient count has every coefficient zero. -/
theorem root_bound (xs : List F) (nd : xs.Nodup) (p : List F)
    (len : p.length ≤ xs.length) (vanishes : ∀ x ∈ xs, eval p x = 0) :
    ∀ a ∈ p, a = 0 := by
  induction xs generalizing p with
  | nil =>
    have h : p = [] := by simpa using len
    simp [h]
  | cons y xs ih =>
    cases p with
    | nil => simp
    | cons a p =>
      obtain ⟨absent, nd'⟩ := List.nodup_cons.mp nd
      have root := vanishes y (by simp)
      have len' : (residual y p).length ≤ xs.length := by
        rw [residual_length]
        simpa using len
      have roots : ∀ x ∈ xs, eval (residual y p) x = 0 := by
        intro x hx
        have ne : x ≠ y := by intro h; subst x; contradiction
        have eq := vanishes x (by simp [hx])
        rw [eval] at root eq
        have h := difference x y p
        grind
      obtain ⟨at_y, tail⟩ := residual_zero y p (ih nd' _ len' roots)
      rw [eval, at_y, Semiring.mul_zero, Semiring.add_zero] at root
      intro z hz
      rcases List.mem_cons.mp hz with eq | he
      · exact eq.trans root
      · exact tail z he

/-- A complete enumeration is a convenient finite-field interface in Std. -/
structure Enumeration (F : Type) where
  elems : List F
  nodup : elems.Nodup
  complete : ∀ z, z ∈ elems

variable [IsCharP F 2]

private theorem fourth_nodup (xs : List F) (nd : xs.Nodup) :
    (xs.map (fun x => x ^ (4 : Nat))).Nodup := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨no, nd'⟩ := List.nodup_cons.mp nd
    rw [List.map_cons, List.nodup_cons]
    refine ⟨?_, ih nd'⟩
    intro h
    obtain ⟨y, hy, eq⟩ := List.mem_map.mp h
    have same : y = x := by grind
    exact no (same ▸ hy)

theorem fourth_surjective (E : Enumeration F) (y : F) :
    ∃ x : F, x ^ (4 : Nat) = y := by
  let xs := E.elems.map (fun x => x ^ (4 : Nat))
  have mem : y ∈ xs := by
    apply Classical.byContradiction
    intro no
    have nd : (y :: xs).Nodup := List.nodup_cons.mpr ⟨no, fourth_nodup E.elems E.nodup⟩
    have le := nd.length_le_of_subset (l₂ := E.elems) (fun z _ => E.complete z)
    simp [xs] at le
    omega
  obtain ⟨x, _, h⟩ := List.mem_map.mp mem
  exact ⟨x,h⟩

/-- These are the only properties needed of the absolute trace, viewed
as taking values in the prime subfield inside F. -/
structure Trace (F : Type) [Field F] where
  tr : F → F
  add : ∀ x y, tr (x + y) = tr x + tr y
  square : ∀ x, tr (x ^ (2 : Nat)) = tr x
  nonzero : ∃ x, tr x ≠ 0

theorem Trace.fourth (T : Trace F) (x : F) : T.tr (x ^ (4 : Nat)) = T.tr x := by
  rw [show x ^ (4 : Nat) = (x ^ (2 : Nat)) ^ (2 : Nat) by grind, T.square, T.square]

omit [IsCharP F 2] in
theorem Trace.nondegenerate (T : Trace F) (z : F) (h : ∀ x, T.tr (x*z) = 0) : z = 0 := by
  apply Classical.byContradiction
  intro nz
  obtain ⟨w, hw⟩ := T.nonzero
  have eq := h (w * z⁻¹)
  rw [Semiring.mul_assoc, CommSemiring.mul_comm z⁻¹, Field.mul_inv_cancel nz,
      Semiring.mul_one] at eq
  exact hw eq

def moment (a b c x : F) := a*x + b*x^(3 : Nat) + c*x^(5 : Nat)

def polarPolynomial (b c y : F) :=
  c^(4 : Nat)*y^(16 : Nat) + b^(4 : Nat)*y^(8 : Nat) + b^(2 : Nat)*y^(2 : Nat) + c*y

theorem polarize (T : Trace F) (a b c x y : F) :
    T.tr (moment a b c (x+y)) =
      T.tr (moment a b c x) + T.tr (moment a b c y) +
      T.tr (x^(4 : Nat) * polarPolynomial b c y) := by
  have h₁ : moment a b c (x+y) = moment a b c x + moment a b c y +
      ((c*x*y^(4 : Nat) + b*x*y^(2 : Nat)) + b*x^(2 : Nat)*y + c*x^(4 : Nat)*y) := by
    unfold moment
    grind
  have h₂ : x^(4 : Nat) * polarPolynomial b c y =
      (c*x*y^(4 : Nat))^(4 : Nat) + (b*x*y^(2 : Nat))^(4 : Nat) +
      (b*x^(2 : Nat)*y)^(2 : Nat) + c*x^(4 : Nat)*y := by
    unfold polarPolynomial
    grind
  rw [h₁, h₂]
  simp only [T.add, T.fourth, T.square]

theorem vanishing_polar (E : Enumeration F) (T : Trace F) {a b c : F}
    (zero : ∀ x, T.tr (moment a b c x) = 0) (y : F) :
    polarPolynomial b c y = 0 := by
  apply T.nondegenerate
  intro z
  obtain ⟨x, hx⟩ := fourth_surjective E z
  have h := polarize T a b c x y
  rw [zero, zero, zero, hx] at h
  grind

/-- Coefficients of the polar polynomial through degree sixteen. -/
def coefficients (b c : F) : List F :=
  [0, c, b^(2 : Nat), 0, 0, 0, 0, 0, b^(4 : Nat), 0, 0, 0, 0, 0, 0, 0, c^(4 : Nat)]

theorem eval_coefficients (b c y : F) :
    eval (coefficients b c) y = polarPolynomial b c y := by
  unfold coefficients polarPolynomial
  simp only [eval]
  grind

/-- Over a field of size greater than sixteen the moment trace separates
the three coefficients. No division by an index is used. -/
theorem separation (E : Enumeration F) (large : 16 < E.elems.length) (T : Trace F)
    (a b c : F) (zero : ∀ x, T.tr (a*x + b*x^(3 : Nat) + c*x^(5 : Nat)) = 0) :
    a = 0 ∧ b = 0 ∧ c = 0 := by
  have roots : ∀ y ∈ E.elems, eval (coefficients b c) y = 0 := by
    intro y _
    rw [eval_coefficients]
    exact vanishing_polar E T (a := a) zero y
  have len : (coefficients b c).length ≤ E.elems.length := large
  have coeff := root_bound E.elems E.nodup _ len roots
  have cz : c = 0 := coeff c (by simp [coefficients])
  have bz₂ : b^(2 : Nat) = 0 := coeff _ (by simp [coefficients])
  have bz : b = 0 := by grind
  refine ⟨T.nondegenerate a ?_, bz, cz⟩
  intro x
  have h := zero x
  rw [bz, cz, Semiring.zero_mul, Semiring.zero_mul, Semiring.add_zero,
    Semiring.add_zero, CommSemiring.mul_comm a] at h
  exact h


/-- Equivalent comparison form. Equal trace profiles give equal triples. -/
theorem profile_injective (E : Enumeration F) (large : 16 < E.elems.length)
    (T : Trace F) {a b c a' b' c' : F}
    (same : ∀ x, T.tr (moment a b c x) = T.tr (moment a' b' c' x)) :
    a = a' ∧ b = b' ∧ c = c' := by
  have h : ∀ x, T.tr (moment (a+a') (b+b') (c+c') x) = 0 := by
    intro x
    have eq : moment (a+a') (b+b') (c+c') x =
        moment a b c x + moment a' b' c' x := by unfold moment; grind
    rw [eq, T.add, same]
    grind
  obtain ⟨ha,hb,hc⟩ := separation E large T (a+a') (b+b') (c+c') h
  grind


/-- Sampling only the nonzero coefficients gives the same conclusion,
since every moment polynomial vanishes at the missing argument zero. -/
theorem nonzero_probes (E : Enumeration F) (large : 16 < E.elems.length)
    (T : Trace F) {a b c a' b' c' : F}
    (same : ∀ x, x ≠ 0 → T.tr (moment a b c x) = T.tr (moment a' b' c' x)) :
    a = a' ∧ b = b' ∧ c = c' := by
  apply profile_injective E large T
  intro x
  by_cases hx : x = 0
  · subst x
    congr 1
    unfold moment
    grind
  · exact same x hx

end BinaryLL.TraceSpan

