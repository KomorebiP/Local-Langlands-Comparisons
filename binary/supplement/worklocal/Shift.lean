import Std

/-!
Stationary classes for the high-line shift. We use E=e*m and S=e*s.
U is the floor of the break bound upstairs. The local field hypotheses
and the construction of the stationary class are supplied by the paper.
-/
set_option autoImplicit false
namespace BinaryLL.Shift

def rightDepth (b U : Nat) : Nat := max (b/2 + 1) (U + 1)
def leftDepth (b U : Nat) : Nat := b + 1 - rightDepth b U

theorem short_window (b E S U : Nat) (low : b ≤ S) (gap : 2*U+S < 2*b)
    (range : 3*S ≤ 2*E) :
    2*U < b ∧ b ≤ 2*(E-S) ∧ U < E-S ∧ 2*(b-(E-S)) ≤ b ∧
    U < (b+1)/2 := by
  omega

theorem depth_pair (b S U : Nat) (long : S < b) (gap : 2*U+S < 2*b) :
    let l := rightDepth b U
    let r := leftDepth b U
    l+r = b+1 ∧ 2*r ≤ b+1 ∧ S < 2*r ∧ S < 2*l ∧ U < l ∧ b < 2*l := by
  simp only [leftDepth, rightDepth]
  omega

theorem precision (b E S U : Nat) (long : S < b) (gap : 2*U+S < 2*b)
    (bound : b ≤ E) :
    let r := leftDepth b U
    let d := min r (b-E/2)
    b < (E-S)+d+r ∧ r ≤ (E-S)+d := by
  have h := depth_pair b S U long gap
  dsimp only at *
  omega

theorem shift_cubic :
    (∀ (m s : Nat), (m = 4 ∧ s ≤ 1) ∨ (m = 5 ∧ s ≤ 3) ∨ (m = 6 ∧ s ≤ 4) →
      3*s ≤ 2*m ∧ 54 + 8*s < 16*m) ∧
    (∀ (m s : Nat), (m = 4 ∧ s = 2) ∨ (m = 5 ∧ s = 4) ∨ (m = 6 ∧ s = 5) →
      ¬ (3*s ≤ 2*m ∧ 54 + 8*s < 16*m)) := by
  constructor <;> intro m s h <;> omega

theorem high_six (m : Nat) (h : 4 ≤ m) (upper : m ≤ 6) :
    27 < 8*m ∧ (m = 4 ∨ m = 5 ∨ m = 6) := by omega

theorem later_jump (y : Nat) (h : y = 7 ∨ y = 8 ∨ y = 9) :
    (y-5 = 2 ∧ y = 7) ∨ (4*(y-5) > 9 ∧ 8 ≤ y) := by omega

theorem later_precision (q : Nat) (hq : 4 ≤ q) :
    8*7 = 4*14 ∧ 2*(12*(1+q/2)-3) > 12*q ∧
    8*(12*(1+q/8)-3) < 8*(12*(1+q/2)-3) := by omega

/-- If both weights are multiplied by a common phase on the matched
class, the added character contributes just its own constant. -/
theorem common_phase {G : Type} [Mul G]
    (assoc : ∀ a b c : G, a*b*c = a*(b*c)) (comm : ∀ a b : G, a*b = b*a)
    (p q u v c t : G) (num : p = c*(t*u)) (den : q = c*v) :
    p*v = t*(u*q) := by
  rw [num, den, assoc, assoc, comm c, assoc, assoc, comm v c]

end BinaryLL.Shift
