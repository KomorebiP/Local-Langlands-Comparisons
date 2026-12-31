import Std

/-!
The eight principal units over F₂ modulo T⁴. Boolean xor and conjunction
realize the coefficient arithmetic. The two probes recover a normalized
multiplicative map without division or a nonvanishing hypothesis.
-/

set_option autoImplicit false
namespace BinaryLL.Quartic
open Lean.Grind

/-- The polynomial 1 + aT + bT² + cT³, truncated modulo T⁴. -/
structure Unit4 where
  a : Bool
  b : Bool
  c : Bool
  deriving Repr, DecidableEq

instance : OfNat Unit4 1 := ⟨⟨false, false, false⟩⟩

/-- Convolution through degree three. -/
instance : Mul Unit4 where
  mul x y := ⟨x.a ^^ y.a,
    x.b ^^ y.b ^^ (x.a && y.a),
    x.c ^^ y.c ^^ (x.a && y.b) ^^ (x.b && y.a)⟩

def power (x : Unit4) : Nat → Unit4
  | 0 => 1
  | n+1 => power x n * x

instance : Pow Unit4 Nat := ⟨power⟩

def g₁ : Unit4 := ⟨true, false, false⟩
def g₃ : Unit4 := ⟨false, false, true⟩
def probe₂ : Unit4 := ⟨true, true, false⟩

theorem third_probe : g₃ = g₁ * probe₂ := by rfl
theorem fourth_power : g₁ ^ (4 : Nat) = 1 := by rfl
theorem second_power : g₃ ^ (2 : Nat) = 1 := by rfl

/-- The exponents are a+2b and c+ab, the latter computed in F₂. -/
def u (x : Unit4) := x.a.toNat + 2 * x.b.toNat
def v (x : Unit4) := (x.c ^^ (x.a && x.b)).toNat

def build (i j : Nat) : Unit4 := g₁ ^ i * g₃ ^ j

theorem coordinate_bounds (x : Unit4) : u x < 4 ∧ v x < 2 := by
  obtain ⟨a,b,c⟩ := x
  cases a <;> cases b <;> cases c <;> decide

theorem reconstruct (x : Unit4) : build (u x) (v x) = x := by
  obtain ⟨a,b,c⟩ := x
  cases a <;> cases b <;> cases c <;> rfl

theorem recover {i j : Nat} (hi : i < 4) (hj : j < 2) :
    u (build i j) = i ∧ v (build i j) = j := by
  have a : i = 0 ∨ i = 1 ∨ i = 2 ∨ i = 3 := by omega
  have b : j = 0 ∨ j = 1 := by omega
  rcases a with h | h | h | h <;> rcases b with k | k <;>
    subst i <;> subst j <;> exact ⟨rfl, rfl⟩

theorem unique_coordinates (x : Unit4) :
    ∃ i j : Nat, i < 4 ∧ j < 2 ∧ g₁ ^ i * g₃ ^ j = x ∧
      ∀ k l : Nat, k < 4 → l < 2 → g₁ ^ k * g₃ ^ l = x → k = i ∧ l = j := by
  have ⟨hu,hv⟩ := coordinate_bounds x
  refine ⟨u x, v x, hu, hv, reconstruct x, ?_⟩
  intro k l hk hl h
  have z := recover hk hl
  change build k l = x at h
  rw [h] at z
  exact ⟨z.1.symm, z.2.symm⟩

theorem mul_coordinates (x y : Unit4) :
    u (x*y) = (u x + u y) % 4 ∧ v (x*y) = (v x + v y) % 2 := by
  obtain ⟨a,b,c⟩ := x
  obtain ⟨d,e,f⟩ := y
  cases a <;> cases b <;> cases c <;> cases d <;> cases e <;> cases f <;>
    exact ⟨rfl,rfl⟩

theorem eq_of_coordinates {x y : Unit4} (hu : u x = u y) (hv : v x = v y) :
    x = y := by
  calc x = build (u x) (v x) := (reconstruct x).symm
       _ = build (u y) (v y) := by rw [hu, hv]
       _ = y := reconstruct y

theorem mul_comm (x y : Unit4) : x*y = y*x := by
  obtain ⟨h,k⟩ := mul_coordinates x y
  obtain ⟨h',k'⟩ := mul_coordinates y x
  apply eq_of_coordinates <;> omega

theorem mul_assoc (x y z : Unit4) : (x*y)*z = x*(y*z) := by
  obtain ⟨h,k⟩ := mul_coordinates x y
  obtain ⟨h',k'⟩ := mul_coordinates y z
  obtain ⟨s,t⟩ := mul_coordinates (x*y) z
  obtain ⟨s',t'⟩ := mul_coordinates x (y*z)
  apply eq_of_coordinates <;> omega

theorem one_mul (x : Unit4) : 1*x = x := by
  obtain ⟨a,b,c⟩ := x
  cases a <;> cases b <;> cases c <;> rfl

section Evaluation
variable {F : Type} [Semiring F]

def Normalized (H : Unit4 → F) : Prop :=
  H 1 = 1 ∧ ∀ x y, H (x*y) = H x * H y

theorem map_power {H : Unit4 → F} (h : Normalized H) (x : Unit4) (i : Nat) :
    H (x ^ i) = H x ^ i := by
  induction i with
  | zero => rw [Semiring.pow_zero]; exact h.1
  | succ i ih =>
    change H (x ^ i * x) = H x ^ (i+1)
    rw [h.2, ih, Semiring.pow_succ]

theorem probe_formula {H : Unit4 → F} (h : Normalized H) (x : Unit4) :
    H x = H g₁ ^ (u x) * (H g₁ * H probe₂) ^ (v x) := by
  calc H x = H (build (u x) (v x)) := congrArg H (reconstruct x).symm
       _ = _ := by unfold build; rw [h.2, map_power h, map_power h, third_probe, h.2]

theorem coefficient_formula {H : Unit4 → F} (h : Normalized H) (a b c : Bool) :
    H ⟨a,b,c⟩ = H g₁ ^ (a.toNat + 2*b.toNat) *
      (H g₁ * H probe₂) ^ ((c ^^ (a && b)).toNat) :=
  probe_formula h ⟨a,b,c⟩

theorem determined {H K : Unit4 → F} (h : Normalized H) (k : Normalized K)
    (a : H g₁ = K g₁) (b : H probe₂ = K probe₂) : H = K := by
  funext x
  rw [probe_formula h x, probe_formula k x, a, b]

end Evaluation


/-- A multiset of labels, presented as a list modulo permutations. -/
def permSetoid (A : Type) : Setoid (List A) where
  r := List.Perm
  iseqv := ⟨List.Perm.refl, List.Perm.symm, List.Perm.trans⟩

abbrev Bag (A : Type) := Quotient (permSetoid A)
variable {A : Type}

def join : Bag A → Bag A → Bag A :=
  Quotient.lift₂ (fun xs ys => Quotient.mk (permSetoid A) (xs ++ ys))
    (by
      intro xs ys xs' ys' hx hy
      apply Quotient.sound
      exact List.Perm.append hx hy)

/-- Each label supplies one already truncated unit polynomial. -/
def productList (f : A → Unit4) : List A → Unit4
  | [] => 1
  | x :: xs => f x * productList f xs

theorem productList_perm (f : A → Unit4) {xs ys : List A} (p : xs.Perm ys) :
    productList f xs = productList f ys := by
  induction p with
  | nil => rfl
  | cons x _ ih => exact congrArg (f x * ·) ih
  | swap x y xs =>
    simp only [productList]
    rw [← mul_assoc, mul_comm (f y) (f x), mul_assoc]
  | trans _ _ ih jh => exact ih.trans jh

theorem productList_append (f : A → Unit4) (xs ys : List A) :
    productList f (xs ++ ys) = productList f xs * productList f ys := by
  induction xs with
  | nil => exact (one_mul _).symm
  | cons x xs ih =>
    simp only [List.cons_append, productList]
    rw [ih, mul_assoc]

def unitPolynomial (f : A → Unit4) : Bag A → Unit4 :=
  Quotient.lift (productList f) (fun _ _ p => productList_perm f p)

/-- Multiset union, retaining repetitions, multiplies the corresponding
polynomials modulo T⁴. -/
theorem unitPolynomial_join (f : A → Unit4) (x y : Bag A) :
    unitPolynomial f (join x y) = unitPolynomial f x * unitPolynomial f y := by
  refine Quotient.inductionOn₂ x y ?_
  exact fun xs ys => productList_append f xs ys

theorem evaluate_join {F : Type} [Semiring F] {H : Unit4 → F} (h : Normalized H)
    (f : A → Unit4) (x y : Bag A) :
    H (unitPolynomial f (join x y)) = H (unitPolynomial f x) * H (unitPolynomial f y) := by
  rw [unitPolynomial_join, h.2]

end BinaryLL.Quartic

