import Std
/-! Coefficients of phase variables as integer exponents. The
    geometric and local representation theory is in Fourier.tex. -/
namespace Fourier

theorem swan (a v w k S : Int)
    (recursion : S-(a+v)*w = k-a*w) : S=v*w+k := by grind

theorem firstOrder (a c v w k : Int) :
    -(a+v)*c + (c+w)*a + (k-a*w) = k-c*v := by grind

theorem reverseOrder (a c v w k : Int) :
    -(c+w)*a + (a+v)*c + (k-c*v) = k-a*w := by grind

-- Auxiliary test with c=1, w=r-1. The coefficients are -n and 0.
theorem auxiliary (a v r : Int) :
    -a*r - (v-a*(r-1)) = -(a+v) ∧
    -(a+v) + r*a + (v-a*(r-1)) = 0 := by
  constructor <;> grind

theorem power (a n : Int) : -a*n = -n*a := by grind

theorem contact (k : Int) :
    6*3+k = 18+k ∧ k-2*3 = -(6-k) ∧ k-1*6 = -(6-k) := by
  omega

-- In 48ths of a turn the two sign changes cancel.
theorem commonChoice (k : Int) :
    (24*(6-k)+24*k) % 48 = 0 := by omega

-- Even normalization, odd square, odd quotient and the k=1 choice.
theorem liftRelations (p q t d : Int) :
    (p + (2*d)*t) - d*(2*t) = p ∧
    2*(p+d*t)-d*(2*t) = 2*p ∧
    (p+d*t)-(q+d*t) = p-q ∧
    2*(p+5*t)-2*t = 2*p+4*(2*t) := by
  constructor
  · grind
  constructor
  · grind
  constructor <;> grind

#print axioms swan
#print axioms firstOrder
#print axioms reverseOrder
#print axioms auxiliary
#print axioms power
#print axioms contact
#print axioms commonChoice
#print axioms liftRelations
end Fourier
