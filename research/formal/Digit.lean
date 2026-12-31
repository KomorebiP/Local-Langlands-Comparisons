import Contact

/-!
Comparison at a regular cubic digit. The finite algebra uses only the
additive zero law and the identity for multiplication by one. Also
check the return of the explicit four-point Fourier matrix.
-/
namespace LocalDigit
open LocalContact

structure Unit3 (k : Type) where
  x : k
  y : k
  z : k

section
variable {k C : Type} [Zero k] [One k] [Add k] [Mul k] [Factors C]

instance : One (Unit3 k) := ⟨⟨0,0,0⟩⟩
instance : Mul (Unit3 k) := ⟨fun p q =>
  ⟨p.x+q.x, p.y+q.y+p.x*q.x, p.z+q.z+p.x*q.y+p.y*q.x⟩⟩

structure Laws (k : Type) [Zero k] [One k] [Add k] [Mul k] : Prop where
  add0 : ∀ x : k, x+0=x
  zeroAdd : ∀ x : k, 0+x=x
  mul0 : ∀ x : k, x*0=0
  zeroMul : ∀ x : k, 0*x=0
  oneMul : ∀ x : k, 1*x=x

def low (x y : k) : Unit3 k := ⟨x,y,0⟩
def high (z : k) : Unit3 k := ⟨0,0,z⟩

theorem split (L : Laws k) (a b c : k) :
    low a b * high c = (⟨a,b,c⟩ : Unit3 k) := by
  change (⟨a+0,b+0+a*0,0+c+a*0+b*0⟩ : Unit3 k) = _
  simp only [L.mul0, L.zeroAdd, L.add0]

theorem cross (L : Laws k) (a b : k) :
    low a 0 * low 0 b = low a b * high (a*b) := by
  rw [split L]
  change (⟨a+0,0+b+a*0,0+0+a*b+0*0⟩ : Unit3 k) = _
  simp only [L.mul0, L.zeroAdd, L.add0]

theorem cubic (L : Laws k) (H J : Character (Unit3 k) C)
    (probes : ∀ a b, H.val (low a b) = J.val (low a b)) (p : Unit3 k) :
    H.val p = J.val p := by
  have top (c : k) : H.val (high c) = J.val (high c) := by
    have e := cross L 1 c
    rw [L.oneMul] at e
    have eH := congrArg H.val e
    have eJ := congrArg J.val e
    rw [H.mul, H.mul, probes, probes, probes] at eH
    rw [J.mul, J.mul] at eJ
    apply Factors.cancel (z := J.val (low 1 c))
    rw [Factors.comm _ (J.val (low 1 c)), ← eH,
        Factors.comm _ (J.val (low 1 c)), ← eJ]
  rcases p with ⟨a,b,c⟩
  rw [← split L, H.mul, J.mul, probes, top]

end

/- F4 is represented by the coefficients on 1 and w, w² = w+1.
   In these coordinates absolute trace is the second bit. -/
abbrev F := Bool × Bool
def times (a b : F) : F :=
  (Bool.xor (a.1 && b.1) (a.2 && b.2),
   Bool.xor (a.1 && b.2) (Bool.xor (a.2 && b.1) (a.2 && b.2)))
def sq (a : F) := times a a
def entry (a v u : F) : Int := if (times (times a u) (sq v)).2 then -1 else 1
def prod (a v u : F) : Int :=
  let row := fun w => entry a v w * entry a w u
  row (false,false) + row (true,false) + row (false,true) + row (true,true)

theorem square (a v u : F) (nz : a ≠ (false,false)) :
    prod a v u = if v = times (sq a) u then 4 else 0 := by
  rcases a with ⟨p,q⟩
  rcases v with ⟨r,s⟩
  rcases u with ⟨t,w⟩
  revert nz
  cases p <;> cases q <;> cases r <;> cases s <;> cases t <;> cases w <;> decide

theorem positive (a : F) : entry a (false,false) (false,false) = 1 := by
  rcases a with ⟨p,q⟩
  cases p <;> cases q <;> decide

/-- Integer parts of the two shifted conductors downstairs. -/
theorem detector_exponents (u : Nat) (hu : u = 1 ∨ u = 3) :
    (2*(4+u) = 10 ∧ 2*4*(2+1) = 24 ∧ u = 1) ∨
    (2*(4+u) = 14 ∧ 2*2*(4+u) = 28 ∧ u = 3) := by omega

#print axioms cross
#print axioms cubic
#print axioms square
#print axioms positive
#print axioms detector_exponents
end LocalDigit
