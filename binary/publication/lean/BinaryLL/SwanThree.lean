import BinaryLL.Quartic

/-! The rank-two Swan-three readout. In the application q is the
normalized first line probe, z is -1 and e is the determinant bit. -/
set_option autoImplicit false
namespace BinaryLL.SwanThree
open Lean.Grind BinaryLL.Quartic
variable {F : Type} [Semiring F]

def g₂ : Unit4 := ⟨false,true,false⟩

theorem square {H : Unit4 → F} (h : Normalized H) (e : Bool) (z : F)
    (second : H g₂ = z ^ e.toNat) : H g₁ ^ (2 : Nat) = z ^ e.toNat := by
  rw [← map_power h, ← second]
  rfl

theorem sign_sum (z : F) (zz : z*z = 1) (x y : Bool) :
    z ^ x.toNat * z ^ y.toNat = z ^ (x ^^ y).toNat := by
  cases x <;> cases y <;>
    simp [Semiring.pow_succ,Semiring.pow_zero,Semiring.one_mul,Semiring.mul_one,zz]

theorem first_two (q z : F) (e : Bool) (sq : q ^ (2 : Nat) = z ^ e.toNat)
    (a b : Bool) :
    q ^ (a.toNat + 2*b.toNat) = q ^ a.toNat * z ^ (e && b).toNat := by
  cases a <;> cases b <;> cases e <;>
    simp [Semiring.pow_succ,Semiring.pow_zero,Semiring.one_mul,Semiring.mul_one] at * <;>
    first | exact sq | (rw [Semiring.mul_assoc,sq] <;> simp [Semiring.mul_one])

/-- The sole remaining probe after the two upper evaluations is H(g₁). -/
theorem readout {H : Unit4 → F} (h : Normalized H) (e : Bool) (z : F)
    (zz : z*z = 1) (second : H g₂ = z ^ e.toNat) (third : H g₃ = z)
    (a b c : Bool) :
    H ⟨a,b,c⟩ =
      H g₁ ^ a.toNat * z ^ ((e && b) ^^ (c ^^ (a && b))).toNat := by
  have ht : H g₁ * H probe₂ = z := by rw [← h.2,← third_probe,third]
  rw [coefficient_formula h,ht,first_two _ _ _ (square h e z second),
      Semiring.mul_assoc,sign_sum z zz]

/-- Numerical bounds for shift estimates. The denominators of the
test slope y=w/m have been cleared. The two final implications are
the only possible top digit of length six. -/
theorem depth_window (m w : Nat) (hp : 0 < m) (small : m ≤ 4)
    (high : m < w) (low : w ≤ 2*m) :
    6*(w-m) > w ∧ 5*(w-m) > w ∨
    (m = 4 ∧ w = 5 ∧ 6*(w-m) > w ∧ 5*(w-m) = w) := by
  omega

theorem lift_precision (m w i : Nat) (high : m < w) (pos : 1 ≤ i) :
    w ≤ m + i*(w-m) ∧ (2 ≤ i → w < m + i*(w-m)) := by
  have h1 := Nat.mul_le_mul_right (w-m) pos
  constructor
  · omega
  · intro h
    have := Nat.mul_le_mul_right (w-m) h
    omega

theorem weak_bounds (m w j : Nat) (high : m < w) :
    j*m ≤ (j-1)*w + m ∧ 2*w < 2*w + 2*(w-m) := by
  have h := Nat.mul_le_mul_left (j-1) (Nat.le_of_lt high)
  rw [Nat.sub_mul j 1 m, Nat.one_mul] at h
  omega

end BinaryLL.SwanThree
