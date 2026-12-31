import BinaryLL.WildSign

/-!
The split trace comparison at the degree-two digit, and two
generating systems of the group of three coefficients over F4.
The characters are given. Local realization and the comparison
on the four calibration probes are external inputs.
-/

set_option autoImplicit false
namespace BinaryLL.QuarticBridge
open Lean.Grind
open BinaryLL.WildSign

section Trace
variable {F : Type} [Field F]

/-- The coefficient h₁ has its own monic correction. -/
structure Coeff (F : Type) where
  a : F
  b : F
  c : F
  d : F

def eval (h : Coeff F) (u : F) := h.a + u*(h.b + u*(h.c + u*h.d))

def normTerm (h : Coeff F) (t : F) : List F → F
  | [] => 0
  | b :: xs => (1/(t+b))*eval h (1/(t+b)) + normTerm h t xs

def dualTerm (h : Coeff F) (t : F) : List F → F
  | [] => 0
  | b :: xs => b*((1/(t+b))*eval h (1/(t+b))) + dualTerm h t xs

def moment (n : Nat) (t : F) : List F → F
  | [] => 0
  | b :: xs => (1/(t+b))^n + moment n t xs

theorem linear (d b v : F) (hne : d+b ≠ 0) :
    d*((1/(d+b))*v) + b*((1/(d+b))*v) = v := by
  rw [← Semiring.right_distrib, ← Semiring.mul_assoc, Field.div_eq_mul_inv,
    Semiring.one_mul, Field.mul_inv_cancel hne, Semiring.one_mul]

theorem trace (h : Coeff F) (d : F) (xs : List F) (hn : Disjoint d xs) :
    d * normTerm h d xs + dualTerm h d xs =
      moment 0 d xs * h.a + moment 1 d xs * h.b +
      moment 2 d xs * h.c + moment 3 d xs * h.d := by
  induction xs with
  | nil =>
    simp only [normTerm, dualTerm, moment]
    grind
  | cons b xs ih =>
    have one := linear d b (eval h (1/(d+b))) (hn b (by simp))
    have rest := ih (fun x hx => hn x (by simp [hx]))
    rw [normTerm, dualTerm, moment, moment, moment, moment]
    unfold eval at *
    grind

theorem signed [IsCharP F 2] {C : Type} [Field C]
    (χ : Character F C) (h : Coeff F) (d : F) (xs : List F) (hn : Disjoint d xs) :
    χ.apply (d * normTerm h d xs) * χ.apply (dualTerm h d xs) *
      χ.apply (moment 0 d xs * h.a) =
    χ.apply (moment 1 d xs * h.b + moment 2 d xs * h.c + moment 3 d xs * h.d) := by
  rw [← χ.add, ← χ.add, trace h d xs hn]
  congr 1
  grind

end Trace

abbrev K := Fin 4

def add (x y : K) : K := ⟨(x.val ^^^ y.val) % 4,by omega⟩

/-- 0, 1, d, d² in that order. -/
def mul (x y : K) : K :=
  if x = 0 ∨ y = 0 then 0 else ⟨1+(x.val+y.val-2)%3,by omega⟩

theorem digit : mul 2 2 = add 2 1 ∧ mul 2 3 = 1 := by decide +kernel

theorem no_root : ∀ x : K, add (add (mul x x) x) 2 ≠ 0 := by decide +kernel

structure Jet where
  a : K
  b : K
  c : K
  deriving DecidableEq, Repr

def unit : Jet := ⟨0,0,0⟩

def prod (x y : Jet) : Jet :=
  ⟨add x.a y.a, add (add x.b y.b) (mul x.a y.a),
    add (add x.c y.c) (add (mul x.a y.b) (mul x.b y.a))⟩

/-- P(d+T)/P(d) computed by Horner evaluation, bit i giving [X^i]P. -/
def horner (p : Nat) : Nat → K × Jet
  | 0 => (0,unit)
  | n+1 =>
    let (v,w) := horner p n
    (add (mul 2 v) (if p.testBit (4-n) then 1 else 0),
     ⟨add (mul 2 w.a) v, add (mul 2 w.b) w.a, add (mul 2 w.c) w.b⟩)

def normalized (p : Nat) : Jet :=
  let (v,w) := horner p 5
  let r := mul v v
  ⟨mul r w.a, mul r w.b, mul r w.c⟩

structure Probes where
  a : Jet
  b : Jet
  c : Jet
  d : Jet
  deriving DecidableEq

def interior : Probes := ⟨⟨1,0,0⟩,⟨2,0,0⟩,⟨3,0,0⟩,⟨1,2,0⟩⟩
def ground : Probes := ⟨normalized 2,normalized 3,normalized 11,normalized 13⟩

theorem ground_values :
    ground = ⟨⟨3,0,0⟩,⟨2,0,0⟩,⟨1,1,3⟩,⟨1,1,2⟩⟩ := by decide +kernel

theorem nonzero :
    (horner 2 5).1 ≠ 0 ∧ (horner 3 5).1 ≠ 0 ∧ (horner 11 5).1 ≠ 0 ∧
    (horner 13 5).1 ≠ 0 ∧ (horner 7 5).1 = 0 := by decide +kernel

def pow (x : Jet) : Nat → Jet
  | 0 => unit
  | n+1 => prod (pow x n) x

def form (g : Probes) (i j : K) (r s : Fin 2) :=
  prod (prod (pow g.a i.val) (pow g.b j.val)) (prod (pow g.c r.val) (pow g.d s.val))

def Covers (g : Probes) : Prop :=
  ∀ a b c : K, ∃ i j : K, ∃ r s : Fin 2, form g i j r s = ⟨a,b,c⟩

set_option maxRecDepth 4096 in
set_option maxHeartbeats 3000000 in
theorem interior_spans : Covers interior := by unfold Covers; decide +kernel

set_option maxRecDepth 4096 in
set_option maxHeartbeats 3000000 in
theorem ground_spans : Covers ground := by unfold Covers; decide +kernel

structure Law (C : Type) [Mul C] [One C] where
  f : Jet → C
  one : f unit = 1
  mult : ∀ x y, f (prod x y) = f x * f y

variable {C : Type} [Mul C] [One C]

theorem pow_eq (A B : Law C) (x : Jet) (h : A.f x = B.f x) (n : Nat) :
    A.f (pow x n) = B.f (pow x n) := by
  induction n with
  | zero => rw [pow,A.one,B.one]
  | succ n ih => rw [pow,A.mult,B.mult,ih,h]

theorem calibrate (A B : Law C) {g : Probes} (hg : Covers g)
    (ha : A.f g.a = B.f g.a) (hb : A.f g.b = B.f g.b)
    (hc : A.f g.c = B.f g.c) (hd : A.f g.d = B.f g.d) (x : Jet) :
    A.f x = B.f x := by
  obtain ⟨a,b,c⟩ := x
  obtain ⟨i,j,r,s,e⟩ := hg a b c
  rw [← e,form,A.mult,B.mult,A.mult,B.mult,A.mult,B.mult,
      pow_eq A B _ ha, pow_eq A B _ hb, pow_eq A B _ hc, pow_eq A B _ hd]

end BinaryLL.QuarticBridge
