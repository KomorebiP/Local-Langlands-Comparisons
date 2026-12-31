import BinaryLL.Jet

/-!
Norm descent from an auxiliary constant-field extension.
The hypotheses describe polynomial groups abstractly. A quadratic
transition gives information only on linear probes. No equality on
arbitrary elements or comparison in rank eight is assumed.
-/
set_option autoImplicit false
namespace BinaryLL.Descent
open Lean.Grind BinaryLL.Jet

variable {F : Type} [CommSemiring F]

inductive Generated {G : Type} (one : G) (mul : G → G → G) (linear : G → Prop) : G → Prop
  | one_mem : Generated one mul linear one
  | line {x} : linear x → Generated one mul linear x
  | product {x y} : Generated one mul linear x → Generated one mul linear y →
      Generated one mul linear (mul x y)

structure Layer (F : Type) [CommSemiring F] where
  G : Type
  unit : G
  mul : G → G → G
  linear : G → Prop
  value : G → F
  normed : value unit = 1
  mult : ∀ x y, value (mul x y) = value x * value y

structure Step (A B : Layer F) where
  norm : B.G → A.G
  norm_one : norm B.unit = A.unit
  norm_mul : ∀ x y, norm (B.mul x y) = A.mul (norm x) (norm y)
  generated : ∀ x, Generated B.unit B.mul B.linear x
  calibrated : ∀ x, B.linear x → B.value x = A.value (norm x)

theorem propagate {A B : Layer F} (s : Step A B) (x : B.G) :
    B.value x = A.value (s.norm x) := by
  induction s.generated x with
  | one_mem => rw [s.norm_one,B.normed,A.normed]
  | line h => exact s.calibrated _ h
  | product _ _ ih jh => rw [s.norm_mul,B.mult,A.mult,ih,jh]

theorem three_steps {A B C D : Layer F} (s : Step A B) (t : Step B C) (u : Step C D)
    (x : D.G) : D.value x = A.value (s.norm (t.norm (u.norm x))) := by
  rw [propagate u,propagate t,propagate s]

theorem power_character {H : Unit6 → F} (h : Normalized H) (n : Nat) :
    Normalized (fun x => H x ^ n) := by
  constructor
  · simp only [h.1]
    induction n with
    | zero => rw [Semiring.pow_zero]
    | succ n ih => rw [Semiring.pow_succ,ih,Semiring.mul_one]
  · intro x y
    simp only [h.2]
    induction n with
    | zero => simp only [Semiring.pow_zero,Semiring.mul_one]
    | succ n ih =>
      rw [Semiring.pow_succ,ih,Semiring.pow_succ,Semiring.pow_succ]
      grind

/-- Calibration on the binary linear and quadratic probes and the top digit. -/
structure Base (A : Layer F) (H : Unit6 → F) (n : Nat) where
  embed : Unit6 → A.G
  one : embed 1 = A.unit
  mul : ∀ x y, embed (x*y) = A.mul (embed x) (embed y)
  lin : A.value (embed g₁) = H g₁ ^ n
  quad : A.value (embed q) = H q ^ n
  top : A.value (embed g₅) = H g₅ ^ n

theorem binary_restriction {A : Layer F} {H : Unit6 → F} {n : Nat}
    (b : Base A H n) (h : Normalized H) (p : Unit6) :
    A.value (b.embed p) = H p ^ n := by
  have valid : Normalized (fun x => A.value (b.embed x)) := by
    constructor
    · simp only [b.one, A.normed]
    · intro x y
      simp only [b.mul, A.mult]
  exact congrFun (determined valid (power_character h n) b.lin b.quad b.top) p

theorem eighth (a : F) (ha : a ^ (8 : Nat) = 1) :
    (a ^ (5 : Nat)) ^ (5 : Nat) = a := by
  have hi : (a ^ (5 : Nat)) ^ (5 : Nat) =
      a ^ (8 : Nat) * (a ^ (8 : Nat) * (a ^ (8 : Nat) * a)) := by
    simp only [Semiring.pow_succ,Semiring.pow_zero,Semiring.one_mul,Semiring.mul_assoc]
  rw [hi,ha,Semiring.one_mul,Semiring.one_mul,Semiring.one_mul]

theorem binary_eighth {H : Unit6 → F} (h : Normalized H) (p : Unit6) :
    H p ^ (8 : Nat) = 1 := by
  rw [← map_power h p 8]
  have hp : p ^ (8 : Nat) = 1 := by
    obtain ⟨a,b,c,d,e⟩ := p
    cases a <;> cases b <;> cases c <;> cases d <;> cases e <;> rfl
  rw [hp,h.1]

/-- One auxiliary extension of degree five and three quadratic steps.
The input v is the arithmetic normalized ratio over the degree-eight field.
Its eighth power follows in the application from the linear calibration
over that field and the exponent of the truncated group. -/
theorem recover_degree_eight {A B C D : Layer F} {H : Unit6 → F}
    (h : Normalized H) (b : Base A H 5) (s : Step A B) (t : Step B C) (u : Step C D)
    (p : Unit6) (x : D.G) (conjugates : s.norm (t.norm (u.norm x)) = b.embed p)
    (v : F) (torsion : v ^ (8 : Nat) = 1)
    (odd_variation : D.value x = v ^ (5 : Nat)) : v = H p := by
  have ev := three_steps s t u x
  rw [odd_variation,conjugates,binary_restriction b h] at ev
  exact (eighth v torsion).symm.trans
    ((congrArg (fun z : F => z ^ (5 : Nat)) ev).trans (eighth _ (binary_eighth h p)))

end BinaryLL.Descent
