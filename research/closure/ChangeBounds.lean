import Std

/-! Arithmetic used in RankChange.tex. The inequalities are cross-multiplied
in integers. There is no finite bound on any of the ranks. -/
namespace ChangeBounds

theorem coordinate (n v e h : Int) (H : n*e-v*h=1) :
    (n-v)*e-v*(h-e)=1 := by grind

theorem slope (n r v w : Int) (H : v*r < w*n) :
    v*(r-w) < w*(n-v) := by grind

theorem quotient (n r v w : Int) :
    n*w = v*w+(n-v)*w ∧
    (n-v)*r-(r-w)*n = (n-v)*w-(r-w)*v := by
  constructor <;> grind

theorem frame (n v t : Int) :
    ((n-v)*t+v*t)%2=(n*t)%2 := by grind

theorem middle (n m : Int) :
    ((n-2*m-1)/2 + m)%2 = ((n-1)/2)%2 := by omega

theorem strictPower (v : Int) : v < 2*(v/2+1) := by omega

theorem rankTwoCases (n r w : Int) (half : 2*r<n) (low : w<r) :
    w = r-1 ∨ (2 ≤ r-w ∧ 2*w < n-2) := by omega

theorem shallower (n r w : Int) (half : 2*r<n) (low : w<r) (pos : 0 < r) :
    n*w < (n-2)*r := by
  have h := Int.mul_le_mul_of_nonneg_left (show w ≤ r-1 by omega) (show 0 ≤ n by omega)
  grind

-- c = r-w. The transformed determinant variation needs 2*w/c < v/2.
theorem strictForward (n r w c : Int) (half : 2*r<n) (hc : c=r-w)
    (drop : 2 ≤ c) (large : 5 ≤ n) : 4*w < c*(n-2) := by
  have h := Int.mul_le_mul_of_nonneg_right drop (show 0 ≤ n-2 by omega)
  omega

-- h = ceil(i*c/r), with arbitrary 1 ≤ i ≤ r.
theorem strictReverse (n r i h : Int) (half : 2*r<n) (hr : 0<r)
    (pos : 0<h) (cut : 2*i ≤ r*h) : n < 2*(n*h-2*i) := by
  have x := Int.mul_lt_mul_of_pos_right half pos
  have y := Int.mul_le_mul_of_nonneg_left (show 1 ≤ h by omega) (show 0 ≤ n by omega)
  grind

theorem mixedHigh (n r j : Int) (half : 2*r<n) (high : n < 2*j) :
    2*r < 2*j ∧ 4*r < 2*n := by omega

theorem mixedTail (n r j c : Int) (half : 2*r<n)
    (high : n < 2*j) (pos : 0<r) (h : 2 ≤ c) :
    2*r < j*c ∧ 4*r < n*c := by
  have h₁ := Int.mul_le_mul_of_nonneg_left h (show 0 ≤ j by omega)
  have h₂ := Int.mul_le_mul_of_nonneg_left h (show 0 ≤ n by omega)
  grind

theorem iteration (f : Int → Int) (d : Int) (period : ∀ i, f (i+d) = f i)
    (i z : Int) : f (i+d*z) = f i := by
  have aux (j : Int) (m : Nat) : f (j+d*m) = f j := by
    induction m with
    | zero => simp
    | succ m ih =>
      rw [show j+d*↑(m+1) = j+d*↑m+d by push_cast; grind, period, ih]
  by_cases hz : z ≥ 0
  · simpa [Int.toNat_of_nonneg hz] using aux i z.toNat
  · have hh := aux (i+d*z) (-z).toNat
    rw [Int.toNat_of_nonneg (by omega), show i+d*z+d*(-z) = i by grind] at hh
    exact hh.symm

-- Monomial intertwiners on a complete ideal chain of any period.
theorem chain (D : Int → Int) (n v e h : Int) (pos : 0 < n)
    (bez : n*e-v*h = 1) (period : ∀ i, D (i+n) = D i)
    (step : ∀ i, D (i+v) ≤ D i) : ∀ i, D i = D 0 := by
  have many (i : Int) (m : Nat) : D (i+v*m) ≤ D i := by
    induction m with
    | zero => simp
    | succ m ih =>
      rw [show i+v*↑(m+1) = i+v*↑m+v by push_cast; grind]
      exact Int.le_trans (step _) ih
  have cyc (i : Int) : D (i+v) = D i := by
    have hh := many (i+v) (n-1).toNat
    rw [Int.toNat_of_nonneg (by omega), show i+v+v*(n-1) = i+n*v by grind,
        iteration D n period] at hh
    exact Int.le_antisymm (step i) hh
  have one (i : Int) : D (i+1) = D i := by
    rw [show i+1 = i+n*e+v*(-h) by grind, iteration D v cyc, iteration D n period]
  intro i
  simpa using iteration D 1 one 0 i

theorem fourDigits (a b c a' b' c' : Int) (lo : a = a') (hi : c = c')
    (total : (a+b+c)%2 = (a'+b'+c')%2) : b%2 = b'%2 := by omega

#print axioms iteration
#print axioms chain
#print axioms fourDigits
#print axioms coordinate
#print axioms slope
#print axioms quotient
#print axioms frame
#print axioms middle
#print axioms strictPower
#print axioms rankTwoCases
#print axioms shallower
#print axioms strictForward
#print axioms strictReverse
#print axioms mixedHigh
#print axioms mixedTail
end ChangeBounds
