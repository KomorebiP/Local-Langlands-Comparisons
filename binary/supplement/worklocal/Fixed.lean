import BinaryLL.Monomial

/-! Finite calculation for induction of a quartic with a weak quadratic
self-twist on its octic induction. The character and norm identities are
mathematical inputs. Probe phases are exponents modulo sixteen. -/
set_option autoImplicit false
set_option maxRecDepth 8192
set_option maxHeartbeats 6000000
namespace BinaryLL.Fixed
open BinaryLL.Monomial

/-- k is the exponent on g1 in eighth roots. The exponents on g3 and
g5 are b and one in signs. The two cubic products have polynomial
1 + T² + T³ = g2 g3 g5 modulo T⁶. -/
def probe (k b e : Nat) : Nat × Nat × Nat × Nat :=
  let cubic := 4*k + 8*b + 8
  (8*e, 8*e + 4*k, 8*e + cubic, cubic)

/-- Recover the four high coefficients by the probe identities, retaining
the prescribed sign on g9 in the g5 equation. -/
def recover (p : Nat × Nat × Nat × Nat) : Nat × Nat × Nat × Nat :=
  let (p1, p2, p3, q3) := p
  let h3 := p1 + p2
  (8*p1%16, (p1+p3+q3)%16, 2*h3%16,
    (16 - (p3+11*p1+h3+8)%16)%16)

theorem induced_digits :
    ∀ k : Fin 8, ∀ b e : Fin 2,
      recover (probe k b e) =
        (0, 8*(k.val%2), 8*(k.val%2), 8*((k.val+b.val)%2)) := by decide

theorem shift_at_five (s : Nat) (hs : s ≤ 2) :
    3*s ≤ 2*5 ∧ 2*15 + 4*s < 4*2*5 := by omega

/-- Exponent of the digit product, measured in signs, for a=0. -/
def digitSign (b j : Nat) := if j = 4 then b else 0
def inducedSign (b j : Nat) := if j = 4 then 1-b else 0

theorem endpoint_cancellation :
    ∀ b : Fin 2, ∀ j : Fin 6,
      (inducedSign b j + (if j.val = 4 then 1 else 0)) % 2 =
      digitSign b j := by decide

/-- Labels with g7 trivial, g1 and g3 sign-valued. -/
def weakRows : List Nat := [0, 8, 32, 40, 64, 72, 96, 104]
def newRows := unresolved.filter (fun i => weakRows.contains i)
def remaining := unresolved.filter (fun i => !(weakRows.contains i))

theorem six_labels : newRows = [8, 40, 64, 72, 96, 104] := by decide

theorem coverage : remaining.length = 38 ∧
    bitCount (matched ||| unionBits newRows) = 218 ∧
    (matched ||| unionBits newRows) &&& unionBits remaining = 0 ∧
    (matched ||| unionBits newRows ||| unionBits remaining) = (1 <<< 256)-1 := by decide

end BinaryLL.Fixed
