import Std

/-!
The even middle digit. The inputs are integral signed traces with the
prescribed absolute values and prime power congruences, together with
Euler's criterion for 2 at odd primes dividing n. Neither a factorization
of n nor the signs of intermediate traces are assumed. All phase identities
are in exponents of exp(pi*i/4), represented by residues modulo eight.
-/
namespace Komorebi.Middle

def Signed (x : Int) : Prop := x = 1 ∨ x = -1

def two (n : Nat) : Int := if n % 8 = 3 ∨ n % 8 = 5 then -1 else 1

def Prime (p : Nat) : Prop :=
  1 < p ∧ ∀ d : Nat, 1 < d → d ∣ p → d = p

def signedTrace (s : Nat → Int) (d : Nat) : Int := 2 ^ (d / 2) * s d

structure TraceInputs (n : Nat) (s : Nat → Int) : Prop where
  signs : ∀ d, d ∣ n → Signed (s d)
  top : s n = 1
  euler : ∀ p, Prime p → p ∣ n → (2 : Int) ^ (p / 2) % p = two p % p
  congr : ∀ d p, Prime p → d * p ∣ n →
    signedTrace s (d * p) % p = signedTrace s d % p

theorem prime_factor (n : Nat) (h : 1 < n) : ∃ p, Prime p ∧ p ∣ n := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases hp : Prime n
    · exact ⟨n, hp, Nat.dvd_refl _⟩
    · apply Classical.byContradiction
      intro hn
      apply hp
      refine ⟨h, ?_⟩
      intro d hd hdv
      by_cases he : d = n
      · exact he
      have hle := Nat.le_of_dvd (by omega : 0 < n) hdv
      obtain ⟨p, hprime, hdiv⟩ := ih d (by omega) hd
      exact False.elim (hn ⟨p, hprime, Nat.dvd_trans hdiv hdv⟩)

theorem odd_divisor {n d : Nat} (hn : n % 2 = 1) (hd : d ∣ n) : d % 2 = 1 := by
  obtain ⟨u, rfl⟩ := hd
  rw [Nat.mul_mod] at hn
  by_cases hz : d % 2 = 0
  · simp [hz] at hn
  · omega

theorem odd_classes {n : Nat} (h : n % 2 = 1) :
    n % 8 = 1 ∨ n % 8 = 3 ∨ n % 8 = 5 ∨ n % 8 = 7 := by omega

theorem two_mul {d p : Nat} (hd : d % 2 = 1) (hp : p % 2 = 1) :
    two (d * p) = two d * two p := by
  unfold two
  rw [Nat.mul_mod d p 8]
  rcases odd_classes hd with h | h | h | h <;>
    rcases odd_classes hp with g | g | g | g <;> rw [h, g] <;> decide

theorem two_signed (n : Nat) : Signed (two n) := by
  unfold two Signed
  split <;> simp

theorem mul_signed {x y : Int} (hx : Signed x) (hy : Signed y) : Signed (x * y) := by
  unfold Signed
  rcases hx with rfl | rfl <;> rcases hy with rfl | rfl <;> decide

theorem signed_pow_odd {x : Int} {d : Nat} (hx : Signed x) (hd : d % 2 = 1) :
    x ^ d = x := by
  have hsq : x * x = 1 := by rcases hx with rfl | rfl <;> decide
  have heven : ∀ k : Nat, x ^ (2*k) = 1 := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
      rw [Nat.mul_succ, Int.pow_add, ih, Int.one_mul]
      change x ^ (1+1) = 1
      rw [Int.pow_succ, Int.pow_succ, Int.pow_zero, Int.one_mul, hsq]
  have he := heven (d/2)
  conv => lhs; arg 2; rw [show d = 2*(d/2)+1 by omega]
  rw [Int.pow_succ, he, Int.one_mul]

theorem pow_congr {x y m : Int} (h : x % m = y % m) (d : Nat) :
    x ^ d % m = y ^ d % m := by
  induction d with
  | zero => simp
  | succ d ih =>
    rw [Int.pow_succ, Int.pow_succ, Int.mul_emod, ih, h, ← Int.mul_emod]

theorem cancel_two_pow {p : Nat} (hp : p % 2 = 1) (k : Nat) {x y : Int}
    (h : (2 ^ k * x) % (p : Int) = (2 ^ k * y) % (p : Int)) :
    x % (p : Int) = y % (p : Int) := by
  have cop : Nat.Coprime p 2 := by
    change p.gcd 2 = 1
    rw [Nat.gcd_comm, Nat.gcd_rec, hp, Nat.gcd_one_left]
  rw [Int.emod_eq_emod_iff_emod_sub_eq_zero, ← Int.dvd_iff_emod_eq_zero,
      ← Int.mul_sub, ← Int.natAbs_dvd_natAbs, Int.natAbs_mul, Int.natAbs_pow] at h
  rw [Int.emod_eq_emod_iff_emod_sub_eq_zero, ← Int.dvd_iff_emod_eq_zero,
      ← Int.natAbs_dvd_natAbs]
  exact (cop.pow_right k).dvd_of_dvd_mul_left h

theorem signed_congr {p : Nat} {x y : Int} (hp : 2 < p) (hx : Signed x)
    (hy : Signed y) (h : x % (p : Int) = y % (p : Int)) : x = y := by
  have he : (x+1) % (p : Int) = (y+1) % (p : Int) := by
    rw [Int.add_emod, h, ← Int.add_emod]
  unfold Signed at hx hy
  rw [Int.emod_eq_of_lt (by omega : 0 ≤ x+1) (by omega : x+1 < (p : Int)),
      Int.emod_eq_of_lt (by omega : 0 ≤ y+1) (by omega : y+1 < (p : Int))] at he
  omega

theorem half_product {d p : Nat} (hp : p % 2 = 1) :
    d * p / 2 = d / 2 + (p / 2) * d := by
  have he : d * p = 2*((p/2)*d)+d := by
    rw [← Nat.mul_assoc, ← Nat.succ_mul, show Nat.succ (2 * (p / 2)) = p by omega,
        Nat.mul_comm]
  omega

theorem two_pow_mul (k d : Nat) :
    (2 : Int) ^ (k*d) = ((2 : Int)^k)^d := by
  induction d with
  | zero => simp
  | succ d ih => rw [Nat.mul_succ, Int.pow_add, ih, Int.pow_succ]

/-- The sign change at a single prime step follows by cancelling 2^(d/2)
in the trace congruence and raising Euler's congruence to the odd power d. -/
theorem trace_step {n d p : Nat} {s : Nat → Int} (hn : n % 2 = 1)
    (H : TraceInputs n s) (hprime : Prime p) (hdp : d * p ∣ n) :
    s d = two p * s (d * p) := by
  have hdn := Nat.dvd_trans (Nat.dvd_mul_right d p) hdp
  have hpn := Nat.dvd_trans (Nat.dvd_mul_left p d) hdp
  have hd := odd_divisor hn hdn
  have hp := odd_divisor hn hpn
  have he := pow_congr (H.euler p hprime hpn) d
  rw [signed_pow_odd (two_signed p) hd] at he
  have hc := H.congr d p hprime hdp
  unfold signedTrace at hc
  rw [half_product hp, Int.pow_add, two_pow_mul, Int.mul_assoc] at hc
  have h := cancel_two_pow hp (d/2) hc
  rw [Int.mul_emod, he, ← Int.mul_emod] at h
  exact signed_congr (by have h1 := hprime.1; omega : 2 < p)
    (H.signs d hdn) (mul_signed (two_signed p) (H.signs _ hdp)) h.symm

/-- Descent through all prime factors of the remaining quotient,
including repetitions. -/
theorem trace_descent {n : Nat} {s : Nat → Int} (hn : n % 2 = 1)
    (H : TraceInputs n s) (d u : Nat) (he : d * u = n) : s d = two u := by
  induction u using Nat.strongRecOn generalizing d with
  | ind u ih =>
    have hu : 0 < u := by
      apply Classical.byContradiction
      intro hz
      rw [show u = 0 by omega, Nat.mul_zero] at he
      omega
    by_cases h1 : u = 1
    · subst u
      rw [Nat.mul_one] at he
      rw [he, H.top]
      decide
    obtain ⟨p, hp, hv⟩ := prime_factor u (by omega)
    obtain ⟨v, rfl⟩ := hv
    have hvp : 0 < v := by
      apply Classical.byContradiction
      intro hz
      rw [show v = 0 by omega, Nat.mul_zero] at hu
      omega
    have hlt : v < p*v := by
      have ha := Nat.mul_le_mul_right v hp.1
      rw [Nat.succ_mul, Nat.one_mul] at ha
      omega
    rw [← Nat.mul_assoc] at he
    have hdp : d * p ∣ n := ⟨v, he.symm⟩
    have hop := odd_divisor hn (Nat.dvd_trans (Nat.dvd_mul_left p d) hdp)
    have hov := odd_divisor hn (show v ∣ n by rw [← he]; exact Nat.dvd_mul_left _ _)
    rw [trace_step hn H hp hdp, ih v hlt (d*p) he, two_mul hop hov]

theorem trace_sign {n : Nat} {s : Nat → Int} (hn : n % 2 = 1)
    (H : TraceInputs n s) : signedTrace s 1 = two n := by
  unfold signedTrace
  rw [trace_descent hn H 1 n (Nat.one_mul n)]
  simp

/- The argument eta is true for i and false for -i. The signed trace of
U is ±1. The phase of tr G is (1-eta)/sqrt 2. Values are exponents modulo 8.
The function pairPhase is applied to the two fourth roots with square -1. -/
def etaExp (eta : Bool) : Nat := if eta then 2 else 6
def traceExp (eta : Bool) : Nat := if eta then 7 else 1
def signExp (x : Int) : Nat := if x = 1 then 0 else 4
def pairPhase (x : Nat) : Nat := if x % 8 = 2 then 1 else 7

/-- If c is the eighth root with G = c U, the phase of c^n is this
exponent since division by the signed trace of U is multiplication by it. -/
def powerPhase (n : Nat) (s : Nat → Int) (eta : Bool) : Nat :=
  (n * (signExp (signedTrace s 1) + traceExp eta)) % 8

theorem eighth_sign {n : Nat} {s : Nat → Int} (hn : n % 2 = 1)
    (H : TraceInputs n s) (eta : Bool) :
    powerPhase n s eta = traceExp (if n % 4 = 1 then eta else !eta) := by
  unfold powerPhase
  rw [trace_sign hn H, Nat.mul_mod n _ 8]
  unfold two
  rcases odd_classes hn with hn8 | hn8 | hn8 | hn8 <;>
    rw [hn8, ← Nat.mod_mod_of_dvd n (by decide : 4 ∣ 8), hn8] <;>
    cases eta <;> decide

/-- For the plus row the field character is inverted. For the minus row
the dual computation uses the character itself. Pass !eta in the first
case and eta in the second. The parameter b is an integral lift of p_a(A). -/
def middleExp (h a b : Nat) (e : Bool) : Nat :=
  (4 * (h * (b+a)) + 4 * (h*b) + etaExp e) % 8

theorem middle_cancellation (h a b : Nat) (e : Bool) :
    middleExp h a b e = (4*(h*a) + etaExp e) % 8 := by
  unfold middleExp
  rw [Nat.mul_add h b a]
  omega

theorem middle_values (h a b : Nat) (e : Bool) :
    middleExp h a b e = 2 ∨ middleExp h a b e = 6 := by
  rw [middle_cancellation]
  cases e <;> simp only [etaExp, Bool.false_eq_true, if_false, if_true] <;> omega

/-- The quotient (1-x)/(1+x) equals x^(-1) for a middle value x.
Equivalently the phase of 1-x times x equals the phase of 1+x. -/
theorem middle_quotient (h a b : Nat) (e : Bool) :
    let x := middleExp h a b e
    (pairPhase (x+4) + x) % 8 = pairPhase x := by
  dsimp only
  rcases middle_values h a b e with hx | hx <;> rw [hx] <;> decide

theorem plus_phase {n h a : Nat} {s : Nat → Int}
    (he : n = 2 * (h*a) + 1) (H : TraceInputs n s) (b : Nat) (eta : Bool) :
    powerPhase n s eta = pairPhase (middleExp h a b (!eta)) := by
  rw [eighth_sign (by omega) H, middle_cancellation]
  unfold pairPhase
  by_cases ho : n % 4 = 1
  · rw [if_pos ho]
    cases eta <;> simp only [Bool.not_false, Bool.not_true, etaExp, traceExp,
      Bool.false_eq_true, if_false, if_true] <;> split <;> omega
  · rw [if_neg ho]
    cases eta <;> simp only [Bool.not_false, Bool.not_true, etaExp, traceExp,
      Bool.false_eq_true, if_false, if_true] <;> split <;> omega

/-- This phase is computed on the dual of the minus row, before taking
the inverse of its centered standard factor. -/
theorem minus_dual_phase {n h a : Nat} {s : Nat → Int}
    (he : n + 1 = 2 * (h*a)) (H : TraceInputs n s) (b : Nat) (eta : Bool) :
    powerPhase n s eta = pairPhase (middleExp h a b eta) := by
  rw [eighth_sign (by omega) H, middle_cancellation]
  unfold pairPhase
  by_cases ho : n % 4 = 1
  · rw [if_pos ho]
    cases eta <;> simp only [etaExp, traceExp,
      Bool.false_eq_true, if_false, if_true] <;> split <;> omega
  · rw [if_neg ho]
    cases eta <;> simp only [Bool.not_false, Bool.not_true, etaExp, traceExp,
      Bool.false_eq_true, if_false, if_true] <;> split <;> omega

end Komorebi.Middle

#print axioms Komorebi.Middle.prime_factor
#print axioms Komorebi.Middle.odd_divisor
#print axioms Komorebi.Middle.odd_classes
#print axioms Komorebi.Middle.two_mul
#print axioms Komorebi.Middle.two_signed
#print axioms Komorebi.Middle.mul_signed
#print axioms Komorebi.Middle.signed_pow_odd
#print axioms Komorebi.Middle.pow_congr
#print axioms Komorebi.Middle.cancel_two_pow
#print axioms Komorebi.Middle.signed_congr
#print axioms Komorebi.Middle.half_product
#print axioms Komorebi.Middle.two_pow_mul
#print axioms Komorebi.Middle.trace_step
#print axioms Komorebi.Middle.trace_descent
#print axioms Komorebi.Middle.trace_sign
#print axioms Komorebi.Middle.eighth_sign
#print axioms Komorebi.Middle.middle_cancellation
#print axioms Komorebi.Middle.middle_values
#print axioms Komorebi.Middle.middle_quotient
#print axioms Komorebi.Middle.plus_phase
#print axioms Komorebi.Middle.minus_dual_phase

