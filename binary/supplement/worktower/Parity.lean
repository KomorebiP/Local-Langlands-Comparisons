import Std

/-!
Swan nine. A last lower group element and the parity of the inducing
break. The inputs include the valuation rules for leading coefficients,
the action on a prime, and the two character breaks. We derive the
leading coefficient on all unit grades, the forced equality of breaks
and the numerical exclusion for the listed projective jump types.
-/
set_option autoImplicit false
namespace BinaryLL.Parity
open Lean.Grind
variable {O F P : Type} [CommRing O] [Field F] [IsCharP F 2] [Field P]

/-- grade i x a means that x/z^i is integral of residue a. In particular
grade i x 0 means that x has valuation strictly above i. -/
structure Grading (O F : Type) [CommRing O] [Field F] where
  grade : Nat → O → F → Prop
  z : O
  prime : grade 1 z 1
  one : grade 0 1 1
  lift : ∀ a : F, ∃ x, grade 0 x a
  add : ∀ {i x y a b}, grade i x a → grade i y b → grade i (x+y) (a+b)
  sub : ∀ {i x y a b}, grade i x a → grade i y b → grade i (x-y) (a-b)
  mul : ∀ {i j x y a b}, grade i x a → grade j y b → grade (i+j) (x*y) (a*b)
  lower : ∀ {i j x a}, i < j → grade j x a → grade i x 0

/-- An action in lower degree l with specified nonzero leading coefficient. -/
structure Action (A : Grading O F) (l : Nat) where
  g : O → O
  one : g 1 = 1
  add : ∀ x y, g (x+y) = g x + g y
  mul : ∀ x y, g (x*y) = g x * g y
  c : F
  nonzero : c ≠ 0
  pos : 0 < l
  lead : A.grade (1+l) (g A.z - A.z) c
  lower : ∀ y, ∃ a, A.grade (1+l) (g y - y) a

variable {A : Grading O F} {l : Nat}

omit [IsCharP F 2] in
theorem power_grade (A : Grading O F) (n : Nat) :
    A.grade n (A.z^n) 1 := by
  induction n with
  | zero => rw [Semiring.pow_zero]; exact A.one
  | succ n ih =>
    have h := A.mul ih A.prime
    rw [Semiring.mul_one, ← Semiring.pow_succ] at h
    exact h

omit [IsCharP F 2] in
theorem moved_prime (s : Action A l) :
    A.grade 1 (s.g A.z) 1 := by
  have e := A.add (A.lower (show 1 < 1+l from Nat.lt_add_of_pos_right s.pos) s.lead) A.prime
  rw [show s.g A.z - A.z + A.z = s.g A.z by grind, show (0:F)+1=1 by grind] at e
  exact e

def coeff (n : Nat) (c : F) := if n%2=1 then c else 0

theorem coeff_step (n : Nat) (c : F) : coeff (n+1) c = coeff n c + c := by
  unfold coeff
  split <;> split <;> first | omega | grind

/-- The automorphism takes z^n to z^n plus an error of grade n+l.
Its residue on this grade is c for odd n and zero for even n. -/
theorem moved_power (s : Action A l) (n : Nat) :
    A.grade (n+l) (s.g (A.z^n) - A.z^n) (coeff n s.c) := by
  induction n with
  | zero =>
    have h := A.lower (show 0+l < 1+l by omega) s.lead
    have e := A.sub h h
    rw [show ∀ x:O, x-x=0 by intros; grind,
        show (0:F)-0=0 by grind] at e
    rw [Semiring.pow_zero, s.one, show (1:O)-1=0 by grind]
    exact e
  | succ n ih =>
    have h₁ := A.mul ih (moved_prime s)
    have h₂ := A.mul (power_grade A n) s.lead
    rw [show n+l+1=n+1+l by omega, Semiring.mul_one] at h₁
    rw [show n+(1+l)=n+1+l by omega, Semiring.one_mul] at h₂
    have e := A.add h₁ h₂
    rw [Semiring.pow_succ, s.mul, coeff_step]
    rw [show (s.g (A.z^n) - A.z^n) * s.g A.z + A.z^n * (s.g A.z-A.z) =
      s.g (A.z^n) * s.g A.z - A.z^n*A.z by grind] at e
    exact e

def unit (A : Grading O F) (n : Nat) (y : O) := 1 + A.z^n * y

omit [IsCharP F 2] in
theorem unit_grade (A : Grading O F) (n : Nat) (hn : 0 < n)
    {d : F} {y : O} (hy : A.grade 0 y d) : A.grade 0 (unit A n y) 1 := by
  have h := A.add A.one (A.lower (show 0<n+0 by omega) (A.mul (power_grade A n) hy))
  rw [Semiring.add_zero] at h
  exact h


/-- Since u has residue one, g(u)-u and g(u)/u-1 have the same
leading coefficient. The additive form avoids taking inverses in O. -/
theorem moved_unit (s : Action A l) (n : Nat) {d : F} {y : O} (hy : A.grade 0 y d) :
    A.grade (n+l) (s.g (unit A n y) - unit A n y) (coeff n s.c * d) := by
  obtain ⟨a,ha⟩ := s.lower y
  have h₁ := A.mul (moved_power s n) hy
  have h₂ := A.mul (power_grade A n) ha
  have h₃ := A.mul (moved_power s n) ha
  have e := A.add (A.add h₁ (A.lower (show n+l+0 < n+(1+l) by omega) h₂))
    (A.lower (show n+l+0 < n+l+(1+l) by omega) h₃)
  rw [Nat.add_zero, Semiring.add_zero, Semiring.add_zero] at e
  unfold unit
  rw [s.add, s.one, s.mul]
  rw [show (s.g (A.z^n)-A.z^n)*y + A.z^n*(s.g y-y) +
          (s.g (A.z^n)-A.z^n)*(s.g y-y) =
          1 + s.g (A.z^n) * s.g y - (1 + A.z^n*y) by grind] at e
  exact e

/-- A character of break b on principal units, with triviality on
grade b+1 expressed as invariance under additive congruence. -/
structure Character (A : Grading O F) (P : Type) [Field P] (b : Nat) where
  val : O → P
  nonzero : ∀ {u}, A.grade 0 u 1 → val u ≠ 0
  mul : ∀ {u v}, A.grade 0 u 1 → A.grade 0 v 1 → val (u*v) = val u * val v
  congr : ∀ {u v}, A.grade 0 v 1 → A.grade b (u-v) 0 → val u = val v
  top : ∃ t a, A.grade b t a ∧ val (1+t) ≠ 1

/-- The quotient character has break l. -/
structure QuotientBreak (s : Action A l) {b : Nat} (χ : Character A P b) : Prop where
  top : ∃ y d, A.grade 0 y d ∧ χ.val (s.g (unit A l y)) ≠ χ.val (unit A l y)
  above : ∀ n, l < n → ∀ {y d}, A.grade 0 y d →
    χ.val (s.g (unit A n y)) = χ.val (unit A n y)

variable {b : Nat} {s : Action A l} {χ : Character A P b}

theorem twice_lower (h : QuotientBreak s χ) : 2*l ≤ b := by
  obtain ⟨y,d,hy,hm⟩ := h.top
  have h₁ := moved_unit s l hy
  by_cases hi : b < l+l
  · exact (hm (χ.congr (unit_grade A l s.pos hy) (A.lower hi h₁))).elim
  · omega

theorem odd_contradiction (h : QuotientBreak s χ) (n : Nat)
    (hn : l < n) (odd : n%2=1) (sum : n+l=b) : False := by
  obtain ⟨t,a,ht,hm⟩ := χ.top
  obtain ⟨y,hy⟩ := A.lift (s.c⁻¹*a)
  have u := unit_grade A n (by omega) hy
  have h₁ := moved_unit s n hy
  rw [sum, coeff, ite_eq_left odd, ← Semiring.mul_assoc, Field.mul_inv_cancel s.nonzero,
    Semiring.one_mul] at h₁
  have h₂ := A.mul u ht
  rw [Nat.zero_add, Semiring.one_mul] at h₂
  have e := A.sub h₁ h₂
  rw [show ∀ p q : O, p-q-q*t = p-q*(1+t) by intros; grind,
      show a-a=0 by grind] at e
  have v := A.add A.one (A.lower (show 0 < b by omega) ht)
  rw [Semiring.add_zero] at v
  have uv := A.mul u v
  rw [Semiring.mul_one] at uv
  have h₃ := χ.congr uv e
  rw [h.above n hn hy, χ.mul u v] at h₃
  have inv := Field.inv_mul_cancel (χ.nonzero u)
  apply hm
  grind


/-- If b-l is odd, it cannot exceed l. -/
theorem forced_break (h : QuotientBreak s χ) (odd : (b-l)%2=1) :
    b = 2*l := by
  have lo := twice_lower h
  by_cases hi : 2*l < b
  · exact (odd_contradiction h (b-l) (by omega) odd (by omega)).elim
  · omega

/-- The break formula is given additively so that no subtraction of
natural numbers discards an inequality. -/
theorem last_jump (h : QuotientBreak s χ) (e j : Nat)
    (odd : e%2=1) (break_eq : b+8*j=l+9*e) :
    b = 2*l ∧ 9*e = 8*j+l ∧ l%2=1 := by
  have lo := twice_lower h
  have eq := forced_break h (by omega)
  omega

theorem single_jump (h : QuotientBreak s χ) (e : Nat)
    (odd : e%2=1) (break_eq : b+8*l=l+9*e) : l = e := by
  have := last_jump h e l odd break_eq
  omega

/-- A nontrivial tame eigencharacter on the highest grade excludes
a jump divisible by e. -/
theorem no_single_jump (h : QuotientBreak s χ) (e : Nat)
    (odd : e%2=1) (break_eq : b+8*l=l+9*e) (nontrivial : ¬ e ∣ l) : False := by
  exact nontrivial (by rw [single_jump h e odd break_eq]; exact Nat.dvd_refl e)

def jump (e j : Nat) : Prop := j%2=1 ∧ 8*j < 9*e ∧ ¬ e ∣ j

theorem order_three (j : Nat) (hj : jump 3 j) : j = 1 := by
  unfold jump at hj
  omega

theorem no_two_order_three (i j : Nat) (hi : jump 3 i) (hj : jump 3 j)
    (lt : i < j) : False := by
  rw [order_three i hi, order_three j hj] at lt
  omega

/-- On a tame base of degree 15, the order-three eigencharacters occur
in grades divisible by five, the order-five ones in grades divisible by three. -/
theorem order_fifteen (p q : Nat) (hp : jump 15 p) (hq : jump 15 q)
    (plane : 5 ∣ p) (four : 3 ∣ q) : p = 5 ∧ (q = 3 ∨ q = 9) := by
  unfold jump at hp hq
  omega

def lastLower (i j r : Nat) := i + 2^r*(j-i)

theorem two_jumps (p q : Nat) (hp : jump 15 p) (hq : jump 15 q)
    (plane : 5 ∣ p) (four : 3 ∣ q) :
    (q < p ∧ p = 5 ∧ lastLower q p 2 = 11) ∨
    (p < q ∧ q = 9 ∧ lastLower p q 1 = 13) := by
  obtain ⟨rfl,h⟩ := order_fifteen p q hp hq plane four
  rcases h with rfl|rfl <;> decide

theorem no_two_order_fifteen (h : QuotientBreak s χ) (p q : Nat)
    (hp : jump 15 p) (hq : jump 15 q) (plane : 5 ∣ p) (four : 3 ∣ q)
    (lower : l = if q < p then lastLower q p 2 else lastLower p q 1)
    (break_eq : b+8*max p q=l+9*15) : False := by
  have := last_jump h 15 (max p q) (by decide) break_eq
  rcases two_jumps p q hp hq plane four with h₁ | h₂ <;>
    split at lower <;> omega

end BinaryLL.Parity

