import BinaryLL.WildLift

/-!
Actual finite sums in the trace of the normalized operator at a prime.
K is the polynomial model of the field of order 16 from Wild675.
We check the paired and self-paired parts after the trace reduction.
The identification of these sums with type characters is a local argument.
-/

set_option autoImplicit false
namespace BinaryLL.InductionSign
open BinaryLL.Wild675 BinaryLL.WildLift

def elems : List K := List.finRange 16

def sign (x : K) : Int := if x = 0 then 1 else -1

def trace4 (x : K) := plus x (squareK x)

def inFour (x : K) := squareK (squareK x) = x

def norm16 (x : K) := mul x (squareK (squareK x))

def anisotropic (c : K) : Int :=
  (elems.map fun x => sign (trace4 (mul c (norm16 x)))).sum

def bilinearRow (a : K) : Int :=
  (elems.map fun v => sign (traceK (mul a (squareK v)))).sum

def hyperbolic (c : K) : Int :=
  (elems.map fun u => bilinearRow (mul c u)).sum

def subfield : List K := elems.filter fun x => decide (squareK (squareK x) = x)

def smallNormSum : Int := (subfield.map fun x => sign (mul x (squareK x))).sum

set_option maxRecDepth 4096
set_option maxHeartbeats 4000000

theorem small_sign : smallNormSum = -2 := by decide +kernel

theorem self_sign : ∀ c : K, c ≠ 0 → squareK (squareK c) = c →
    anisotropic c = -4 := by decide +kernel

theorem row_sum : ∀ a : K, bilinearRow a = (if a = 0 then 16 else 0) := by
  decide +kernel

def collapsed (c : K) : Int :=
  (elems.map fun u => if mul c u = 0 then (16 : Int) else 0).sum

theorem paired_sign (c : K) (hc : c ≠ 0) : hyperbolic c = 16 := by
  have h : bilinearRow = fun a => if a = 0 then 16 else 0 := funext row_sum
  have s : ∀ a : K, a ≠ 0 → collapsed a = 16 := by decide +kernel
  unfold hyperbolic
  rw [h]
  exact s c hc

theorem quartic_sign (c b : K) (hc : c ≠ 0) (hb : b ≠ 0) (h : inFour b) :
    hyperbolic c * anisotropic b = -64 := by
  rw [paired_sign c hc, self_sign b hb h]
  rfl

def coeff (d a : K) : K :=
  mul (plus d (squareK d)) (plus a (invK a))

def fixedCoeff (d a : K) : K :=
  let s := mul (squareK (squareK a)) (invK a)
  mul (plus d (squareK (squareK d))) (plus s (squareK (squareK s)))

theorem coeff_nonzero : ∀ d a : K, squareK d ≠ d → squareK (squareK a) ≠ a →
    coeff d a ≠ 0 := by decide +kernel

theorem fixed_coeff : ∀ d a : K, squareK (squareK d) ≠ d →
    squareK (squareK a) ≠ a → fixedCoeff d a ≠ 0 ∧
    squareK (squareK (fixedCoeff d a)) = fixedCoeff d a := by decide +kernel

theorem full_trace (d a : K) (hd : squareK (squareK d) ≠ d)
    (ha : squareK (squareK a) ≠ a) :
    hyperbolic (coeff d a) * anisotropic (fixedCoeff d a) = -64 := by
  have h : squareK d ≠ d := by
    intro bad
    exact hd (by rw [bad, bad])
  exact quartic_sign _ _ (coeff_nonzero d a h ha)
    (fixed_coeff d a hd ha).1 (fixed_coeff d a hd ha).2

theorem doubled_trace (d a : K) (hd : squareK d ≠ d)
    (ha : squareK (squareK a) ≠ a) : hyperbolic (coeff d a) = 16 :=
  paired_sign _ (coeff_nonzero d a hd ha)

end BinaryLL.InductionSign
