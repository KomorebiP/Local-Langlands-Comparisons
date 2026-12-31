import Std

/-!
Comparison of the two residual phases at a degree-four digit.
All computations are in a common field, possibly an extension of the
residue field. The noncollision hypothesis is explicit. Repeated digits
are retained and the empty list is permitted.
-/

set_option autoImplicit false
namespace BinaryLL.WildSign
open Lean.Grind

variable {F : Type} [Field F]

def Disjoint (d : F) (xs : List F) : Prop := ∀ b ∈ xs, d + b ≠ 0

/-- Sum of 1/(d+b) with multiplicities. -/
def inverseSum (d : F) : List F → F
  | [] => 0
  | b :: xs => 1/(d+b) + inverseSum d xs

def forward (d s : F) (xs : List F) : F :=
  d*s*(inverseSum d xs)^(2 : Nat)

def reverse (d s : F) : List F → F
  | [] => 0
  | b :: xs => b*s/(d+b)^(2 : Nat) + reverse d s xs

private theorem split {b d : F} {xs : List F} (h : Disjoint d (b :: xs)) :
    d + b ≠ 0 ∧ Disjoint d xs :=
  ⟨h _ (by simp), fun x hx => h x (by simp [hx])⟩

theorem single {d b : F} (s : F) (nz : d+b ≠ 0) :
    d*s*(1/(d+b))^(2 : Nat) + b*s/(d+b)^(2 : Nat) = s*(1/(d+b)) := by
  have inv := Field.mul_inv_cancel nz
  have sq : (d+b)^(2 : Nat) ≠ 0 := by grind
  have inv' := Field.mul_inv_cancel sq
  simp only [Field.div_eq_mul_inv]
  grind

/-- A direct product-rule polynomial evaluation, valid over any field. -/
def polynomial (d : F) : List F → F
  | [] => 1
  | b :: xs => (d+b) * polynomial d xs

def derivative (d : F) : List F → F
  | [] => 0
  | b :: xs => polynomial d xs + (d+b) * derivative d xs

theorem polynomial_ne {d : F} {xs : List F} (h : Disjoint d xs) :
    polynomial d xs ≠ 0 := by
  induction xs with
  | nil => exact Ne.symm Field.zero_ne_one
  | cons b xs ih =>
    obtain ⟨nz, tail⟩ := split h
    have nonzero := ih tail
    rw [polynomial]
    grind

theorem log_derivative {d : F} {xs : List F} (h : Disjoint d xs) :
    inverseSum d xs = derivative d xs / polynomial d xs := by
  have prod : polynomial d xs * inverseSum d xs = derivative d xs := by
    induction xs with
    | nil => rw [polynomial, inverseSum, derivative, Semiring.mul_zero]
    | cons b xs ih =>
      obtain ⟨nz, tail⟩ := split h
      have recEq := ih tail
      have inv := Field.mul_inv_cancel nz
      rw [polynomial, inverseSum, derivative, Field.div_eq_mul_inv]
      grind
  rw [← prod, Field.div_eq_mul_inv, CommSemiring.mul_comm (polynomial d xs),
    Semiring.mul_assoc, Field.mul_inv_cancel (polynomial_ne h), Semiring.mul_one]

variable [IsCharP F 2]

/-- The quadratic cross terms vanish in characteristic two. -/
theorem forward_cons (d s b : F) (xs : List F) :
    forward d s (b :: xs) =
      d*s*(1/(d+b))^(2 : Nat) + forward d s xs := by
  unfold forward
  rw [inverseSum]
  grind

theorem combine {d : F} (s : F) {xs : List F} (h : Disjoint d xs) :
    forward d s xs + reverse d s xs = s * inverseSum d xs := by
  induction xs with
  | nil =>
    unfold forward
    rw [inverseSum, reverse]
    grind
  | cons b xs ih =>
    obtain ⟨nz, tail⟩ := split h
    have one := single s nz
    have rest := ih tail
    rw [forward_cons, reverse, inverseSum]
    grind

theorem combine_polynomial {d : F} (s : F) {xs : List F} (h : Disjoint d xs) :
    forward d s xs + reverse d s xs = s * (derivative d xs / polynomial d xs) := by
  rw [combine s h, log_derivative h]

variable {C : Type} [Field C]

/-- A normalized additive character with values in a coefficient field. -/
structure Character (F C : Type) [Field F] [Field C] where
  apply : F → C
  zero : apply 0 = 1
  add : ∀ x y, apply (x+y) = apply x * apply y

theorem Character.square (χ : Character F C) (x : F) :
    χ.apply x * χ.apply x = 1 := by
  rw [← χ.add, show x+x = 0 by grind, χ.zero]

theorem Character.self_inverse (χ : Character F C) (x : F) :
    (χ.apply x)⁻¹ = χ.apply x := by
  have sq := χ.square x
  have nz : χ.apply x ≠ 0 := by
    intro eq
    rw [eq, Semiring.zero_mul] at sq
    exact Field.zero_ne_one sq
  calc
    (χ.apply x)⁻¹ = (χ.apply x * χ.apply x) * (χ.apply x)⁻¹ := by
      rw [sq, Semiring.one_mul]
    _ = χ.apply x := by rw [Semiring.mul_assoc, Field.mul_inv_cancel nz, Semiring.mul_one]

theorem Character.ratio (χ : Character F C) (x y : F) :
    χ.apply x / χ.apply y = χ.apply (x+y) := by
  rw [Field.div_eq_mul_inv, χ.self_inverse, χ.add]

theorem character_ratio (χ : Character F C) {d : F} (s : F) {xs : List F}
    (h : Disjoint d xs) :
    χ.apply (forward d s xs) / χ.apply (reverse d s xs) =
      χ.apply (s * inverseSum d xs) := by
  rw [χ.ratio, combine s h]

/-- Trace values in the two-element additive group. -/
def sign (b : Bool) : C := if b then -1 else 1

def traceCharacter (tr : F → Bool) (add : ∀ x y, tr (x+y) = (tr x ^^ tr y)) :
    Character F C where
  apply x := sign (tr x)
  zero := by
    have h := add 0 0
    rw [Semiring.add_zero, Bool.xor_self] at h
    rw [h]
    rfl
  add x y := by
    rw [add]
    cases tr x <;> cases tr y <;> simp [sign] <;> grind

theorem trace_sign (tr : F → Bool) (add : ∀ x y, tr (x+y) = (tr x ^^ tr y))
    {d : F} (s : F) {xs : List F} (h : Disjoint d xs) :
    (sign (tr (forward d s xs)) : C) / sign (tr (reverse d s xs)) =
      sign (tr (s * inverseSum d xs)) :=
  character_ratio (traceCharacter tr add) s h

/-- With digits in an extension, use the character of the ground field
on the descended arguments. This does not identify its sign with the
absolute trace sign of a larger field. -/
theorem descended_ratio {K : Type} [Field K] [IsCharP K 2]
    (χ : Character K C) (lift : K → F)
    (inj : ∀ x y, lift x = lift y → x = y)
    (add : ∀ x y, lift (x+y) = lift x + lift y)
    {d s : F} {xs : List F} (h : Disjoint d xs)
    (p q z : K) (fp : lift p = forward d s xs)
    (rq : lift q = reverse d s xs) (target : lift z = s * inverseSum d xs) :
    χ.apply p / χ.apply q = χ.apply z := by
  have eq : p + q = z := inj _ _ (by rw [add, fp, rq, combine s h, target])
  rw [χ.ratio, eq]


omit [IsCharP F 2] in
theorem inverseSum_perm (d : F) {xs ys : List F} (h : xs.Perm ys) :
    inverseSum d xs = inverseSum d ys := by
  induction h with
  | nil => rfl
  | cons x _ ih => rw [inverseSum, inverseSum, ih]
  | swap x y xs => simp only [inverseSum]; grind
  | trans _ _ h k => exact h.trans k

/-- The algebraic properties needed from relative Frobenius. -/
structure Frobenius (F : Type) [Field F] where
  run : F → F
  zero : run 0 = 0
  one : run 1 = 1
  add : ∀ x y, run (x+y) = run x + run y
  mul : ∀ x y, run (x*y) = run x * run y

omit [IsCharP F 2] in
theorem Frobenius.reciprocal (σ : Frobenius F) {x : F} (nz : x ≠ 0) :
    σ.run (1/x) = 1/(σ.run x) := by
  have h := congrArg σ.run (Field.mul_inv_cancel nz)
  rw [σ.mul, σ.one] at h
  have nd : σ.run x ≠ 0 := by
    intro eq
    rw [eq, Semiring.zero_mul] at h
    exact Field.zero_ne_one h
  rw [Field.div_eq_mul_inv, Semiring.one_mul, Field.div_eq_mul_inv, Semiring.one_mul]
  have z := Field.mul_inv_cancel nd
  grind

omit [IsCharP F 2] in
theorem Frobenius.transport (σ : Frobenius F) {d : F} {xs : List F}
    (h : Disjoint d xs) :
    σ.run (inverseSum d xs) = inverseSum (σ.run d) (xs.map σ.run) := by
  induction xs with
  | nil => exact σ.zero
  | cons b xs ih =>
    obtain ⟨nz,tail⟩ := split h
    rw [List.map_cons, inverseSum, inverseSum, σ.add, σ.reciprocal nz,
        σ.add, ih tail]

/-- With Frobenius-stable input and ground d,s, all three arguments
belong to the fixed field. Individual summands need not belong to it. -/
theorem fixed_arguments (σ : Frobenius F) {d s : F} {xs : List F}
    (h : Disjoint d xs) (hd : σ.run d = d) (hs : σ.run s = s)
    (stable : (xs.map σ.run).Perm xs) :
    σ.run (forward d s xs) = forward d s xs ∧
    σ.run (reverse d s xs) = reverse d s xs ∧
    σ.run (s * inverseSum d xs) = s * inverseSum d xs := by
  have inv := σ.transport h
  rw [hd, inverseSum_perm d stable] at inv
  have target : σ.run (s * inverseSum d xs) = s * inverseSum d xs := by
    rw [σ.mul, hs, inv]
  have fwd : σ.run (forward d s xs) = forward d s xs := by
    unfold forward
    rw [show inverseSum d xs ^ (2 : Nat) = inverseSum d xs * inverseSum d xs by grind,
      σ.mul, σ.mul, σ.mul, hd, hs, inv]
  have sum := combine s h
  have eq := congrArg σ.run sum
  rw [σ.add, fwd, target] at eq
  exact ⟨fwd, by grind, target⟩


/-- Lower tests have all digits zero. Their sign is the m-th power of
the rank-one sign. -/
theorem lower_standard (χ : Character F C) {d : F} (s : F) (m : Nat) (nz : d ≠ 0) :
    χ.apply (forward d s (List.replicate m 0)) / χ.apply (reverse d s (List.replicate m 0))
      = χ.apply (s/d) ^ m := by
  have h : Disjoint d (List.replicate m 0) := by
    intro b hb
    have hb' := List.eq_of_mem_replicate hb
    rw [hb', Semiring.add_zero]
    exact nz
  rw [character_ratio χ s h]
  clear h
  induction m with
  | zero => rw [List.replicate_zero, inverseSum, Semiring.mul_zero, χ.zero, Semiring.pow_zero]
  | succ m ih =>
    rw [List.replicate_succ, inverseSum, Semiring.add_zero, Semiring.left_distrib,
      χ.add, ih, Semiring.pow_succ]
    rw [Field.div_eq_mul_inv, Field.div_eq_mul_inv, Semiring.one_mul, CommSemiring.mul_comm]

end BinaryLL.WildSign

