import Std

/-!
A division-free half-rank generation theorem.  A coefficient stream stands
for a binary power series.  Only the first n entries are observed.  We
prove constancy for every codomain under the indicated multiplications.
In particular one may apply this to the truth value of equality of two
unit characters.  There is no hypothesis about the order of the characters.
-/
namespace BinaryLL.Generation

abbrev Series := Nat → Bool

def shift (a : Nat) (x : Series) : Series :=
  fun i => if a ≤ i then x (i-a) else false

/-- Multiplication by 1 + T^a. -/
def bin (a : Nat) (x : Series) : Series := fun i => x i ^^ shift a x i

/-- Multiplication by 1 + T^a + T^b. This is the identity when a=b. -/
def tri (a b : Nat) (x : Series) : Series :=
  fun i => (x i ^^ shift a x i) ^^ shift b x i

def Agree (j : Nat) (x y : Series) := ∀ i, i < j → x i = y i

theorem cross (a b i : Nat) (x : Series) :
    bin b (bin a x) i = (tri a b x i ^^ shift (a+b) x i) := by
  unfold bin tri shift
  by_cases h : b ≤ i
  · by_cases k : a ≤ i-b
    · simp only [h,k,show a+b ≤ i by omega,↓reduceIte]
      simp only [show i-b-a = i-(a+b) by omega, Bool.xor_assoc]
    · simp [h, k, show ¬a+b ≤ i by omega]
  · simp [h, show ¬a+b ≤ i by omega]

theorem bin_fix {a : Nat} (h : 0 < a) (x : Series) : bin a x 0 = x 0 := by
  simp [bin,shift, Nat.not_le.mpr h]

theorem tri_fix {a b : Nat} (ha : 0 < a) (hb : 0 < b) (x : Series) :
    tri a b x 0 = x 0 := by
  simp [tri,shift,Nat.not_le.mpr ha,Nat.not_le.mpr hb]

private theorem flip (u v w z : Bool) (ne : u ≠ v) :
    (((u ^^ w) ^^ z) ^^ true) = ((v ^^ w) ^^ z) := by
  cases u <;> cases v <;> cases w <;> cases z <;> simp_all

theorem correctLow {j : Nat} {x y : Series} (_pos : 0 < j)
    (hx : x 0 = true) (h : Agree j x y) (hne : x j ≠ y j) :
    Agree (j+1) (bin j x) y := by
  intro i hi
  by_cases k : i < j
  · simp [bin,shift,Nat.not_le.mpr k,h i k]
  · have e : i = j := by omega
    subst i
    simp [bin,shift,hx]
    cases h₁ : x j <;> cases h₂ : y j <;> simp_all

theorem correctHigh {a b : Nat} {x y : Series} (ha : 0 < a) (hb : 0 < b)
    (hx : x 0 = true) (h : Agree (a+b) x y) (hne : x (a+b) ≠ y (a+b)) :
    Agree (a+b+1) (bin b (bin a x)) (tri a b y) := by
  intro i hi
  have earlier (c : Nat) (hc : 0 < c) : shift c x i = shift c y i := by
    unfold shift
    split
    · apply h
      omega
    · rfl
  rw [cross]
  by_cases k : i < a+b
  · simp only [tri, earlier a ha, earlier b hb, h i k]
    simp [shift,Nat.not_le.mpr k]
  · have e : i = a+b := by omega
    subst i
    simp only [tri, earlier a ha, earlier b hb]
    rw [show shift (a+b) x (a+b) = true by simp [shift,hx]]
    exact flip _ _ _ _ hne

/-- Equality modulo T^n and invariance under multiplication by the displayed
low-degree polynomials force constancy on every unit, uniformly in n. -/
theorem halfRank {α : Sort _} (n b : Nat) (bound : n ≤ 2*b+1) (f : Series → α)
    (trunc : ∀ x y, Agree n x y → f x = f y)
    (binv : ∀ i, 0 < i → i ≤ b → ∀ x, x 0 = true → f (bin i x) = f x)
    (triv : ∀ i, 0 < i → i ≤ b → ∀ x, x 0 = true → f (tri i b x) = f x)
    (x y : Series) (hx : x 0 = true) (hy : y 0 = true) : f x = f y := by
  suffices step : ∀ k j, n ≤ k+j → ∀ X Y : Series, X 0 = true → Y 0 = true →
      0 < j → Agree j X Y → f X = f Y by
    apply step n 1 (by omega) x y hx hy (by decide)
    intro i hi
    have : i = 0 := by omega
    rw [this,hx,hy]
  intro k
  induction k with
  | zero =>
    intro j hj X Y _ _ _ h
    exact trunc X Y (fun i hi => h i (by omega))
  | succ k ih =>
    intro j hj X Y hX hY jp h
    by_cases done : n ≤ j
    · exact trunc X Y (fun i hi => h i (by omega))
    by_cases eq : X j = Y j
    · apply ih (j+1) (by omega) X Y hX hY (by omega)
      intro i hi
      by_cases same : i=j
      · exact same.symm ▸ eq
      · exact h i (by omega)
    by_cases low : j ≤ b
    · rw [← binv j jp low X hX]
      exact ih (j+1) (by omega) _ Y ((bin_fix jp X).trans hX) hY
        (by omega) (correctLow jp hX h eq)
    · let a := j-b
      have hap : 0 < a := by omega
      have bp : 0 < b := by omega
      have le : a ≤ b := by omega
      have hj' : a+b = j := by omega
      have hu := (bin_fix hap X).trans hX
      rw [← binv a hap le X hX, ← binv b bp (Nat.le_refl _) _ hu,
          ← triv a hap le Y hY]
      exact ih (a+b+1) (by omega) _ _ ((bin_fix bp _).trans hu)
        ((tri_fix hap bp Y).trans hY) (by omega)
        (correctHigh hap bp hX (hj' ▸ h) (hj' ▸ eq))

end BinaryLL.Generation
