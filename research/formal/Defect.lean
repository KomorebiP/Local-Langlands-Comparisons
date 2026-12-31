import Contact

/-!
Integer precision and multiplicativity in the quotient of two line sums.
The Herbrand contact formula, norm comparison, additive character matching
and the existence of the critical minimum are mathematical inputs.
-/
namespace LocalDefect
open LocalContact

theorem odd_min (e cut base valTwo valIndex m : Nat)
    (ram : e ≤ valTwo) (even : valTwo ≤ valIndex)
    (Eisenstein : e ≤ base) (bound : cut ≤ 3*e)
    (minimum : base + valIndex + m ≤ cut)
    (strict : valTwo < m) : False := by omega

theorem missed_first (e base valTerm j m : Nat)
    (hbase : e ≤ base) (he : e ≤ valTerm) (hj : 0 < j) (hm : 0 < m) :
    2*e < base + valTerm + j*m := by
  have pos := Nat.mul_pos hj hm
  omega

theorem carry (a e m : Nat) (small : a ≤ e) (above : a < m)
    (near : m ≤ 2*a) :
    0 < m-a ∧ m-a ≤ a ∧ (m-a)+(a+1) = m+1 ∧
    m+1-2*(m-a) ≤ a ∧ m+1 ≤ 2*(m-a)+e ∧ a+1 ≤ (m-a)+e := by omega

theorem stationary_near (m a : Nat) (above : a < m) (near : m ≤ 2*a) :
    2*(a+1) > m ∧ m+1-(a+1) = m-a := by omega

theorem stationary_far (m a : Nat) (far : 2*a < m) :
    m-a > a ∧ 2*(m-a) > m ∧ m+1-(m-a) = a+1 := by omega

section
variable {A C : Type} [Factors C]

-- The character equation for the quotient is written without division:
-- raw x = eta x * h x. Each function has the same multiplicative defect.
theorem quotient (op : A → A → A) (raw h eta : A → C) (defect : A → A → C)
    (hr : ∀ x y, raw (op x y) = raw x * raw y * defect x y)
    (hh : ∀ x y, h (op x y) = h x * h y * defect x y)
    (eq : ∀ x, raw x = eta x * h x) (x y : A) :
    eta (op x y) = eta x * eta y := by
  apply Factors.cancel (z := h (op x y))
  rw [← eq, hr, hh, eq x, eq y]
  ac_rfl

theorem transfer {B : Type} (op : A → A → A) (op' : B → B → B)
    (f : B → A) (h : A → C) (defect : A → A → C) (defect' : B → B → C)
    (m : ∀ x y, f (op' x y) = op (f x) (f y))
    (hd : ∀ x y, defect (f x) (f y) = defect' x y)
    (hh : ∀ x y, h (op x y) = h x * h y * defect x y) (x y : B) :
    h (f (op' x y)) = h (f x) * h (f y) * defect' x y := by rw [m, hh, hd]
end

#print axioms odd_min
#print axioms missed_first
#print axioms carry
#print axioms stationary_near
#print axioms stationary_far
#print axioms quotient
#print axioms transfer
end LocalDefect
