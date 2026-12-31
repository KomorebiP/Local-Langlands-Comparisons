import BinaryLL.WildLift

/-!
Comparison of the two finite expressions at the matched quartic.
We use the three nonidentity Frobenius powers on the four-bit field.
The prime term of the inducing character and the value of the dual
test both contain the same mixed-characteristic bit.
-/

set_option autoImplicit false
namespace BinaryLL.WildMatch
open BinaryLL.Wild675 BinaryLL.WildLift

def term (o : Orbit) (i : Exp) (a : Fin 4) : K :=
  mul (mul (digit (rep o)) (digit i)) (squareK (invK (diff o a)))

def trace (x : K) : Bit := ⟨(traceK x).val, trace_bit x⟩

def forward (o : Orbit) (i : Exp) : Bit :=
  trace (plus (term o i 1) (plus (term o i 2) (term o i 3)))

def reverse (o : Orbit) (i : Exp) : Bit :=
  trace (plus (term o (frob 1 i) 1)
              (plus (term o (frob 2 i) 2) (term o (frob 3 i) 3)))

set_option maxRecDepth 4096 in
set_option maxHeartbeats 2000000 in
theorem trace_comparison :
    ∀ o : Orbit, ∀ i : Exp, forward o i + reverse o i = correction o i := by
  decide +kernel

def bitPhase (i : Bit) : Phase := 15 * (⟨i.val, by omega⟩ : Phase)

theorem bit_add : ∀ a b : Bit, bitPhase (a+b) = bitPhase a + bitPhase b := by
  decide +kernel

theorem bit_neg : ∀ a : Bit, -bitPhase a = bitPhase a := by decide +kernel

theorem double_add : ∀ i j : Exp,
    doubleExp (i+j) = doubleExp i + doubleExp j := by decide +kernel

/-- Logarithm of the quadratic character ℓ(S) in thirtieth roots. -/
def ell (x : Center) := bitPhase x.lift + doubleExp (8*x.delta*x.z)

/-- Logarithm of α(T), retaining the prime sign and the bit ρ(-s). -/
def first (x : Center) (e : Bit) : Phase :=
  15 + ell x + bitPhase e + doubleExp (x.delta*g x.orbit) +
    bitPhase (forward x.orbit x.z)

/-- Logarithm of the character on the dualized test at B₀. -/
def second (x : Center) (e : Bit) (p : Exp) : Phase :=
  15 + bitPhase e + bitPhase (reverse x.orbit x.z) -
    doubleExp (p*(x.z + 2*g x.orbit))

def split (x : Center) (e : Bit) (p : Exp) : Phase := second x e p - first x e

open Lean.Grind

theorem prime_cancels (x : Center) (p : Exp) : split x 0 p = split x 1 p := by
  unfold split first second
  grind

theorem tame (j i a p : Exp) :
    (8*j+p)*(i+2*a) = (8*j*i + j*a) + p*(i+2*a) := by
  have h := square_root j
  grind

/-- The observed split value is the same arithmetic phase for each
tame twist, either centered lift and either value of the prime bit. -/
theorem match_phase (x : Center) (e : Bit) (p : Exp) :
    split x e p = coincident x p := by
  change split x e p = bitPhase (x.lift + correction x.orbit x.z) -
    doubleExp ((8*x.delta+p)*(x.z + 2*g x.orbit))
  rw [← trace_comparison, bit_add, bit_add, tame, double_add, double_add]
  unfold split first second ell
  have hl := bit_neg x.lift
  have hf := bit_neg (forward x.orbit x.z)
  grind

theorem opposite (x : Center) (e : Bit) (p : Exp) :
    split { x with lift := x.lift + 1 } e p = split x e p + 15 := by
  rw [match_phase,match_phase,coincident_flip]

/-- End-to-end inverse from split formulas, conditional on the local
description of the observation (including identification of the orbit). -/
def observations (x : Center) (e : Bit) : Observed :=
  ⟨x.orbit, squareLine x.orbit x.delta, split x e 0, split x e 1⟩

theorem inverse_on_split (n : Fin 1350) (e : Bit) :
    encode (decode (observations (unpack n) e)) = n := by
  unfold observations
  rw [match_phase,match_phase]
  exact (congrArg encode (decode_observe (unpack n))).trans (encode_unpack n)

end BinaryLL.WildMatch
