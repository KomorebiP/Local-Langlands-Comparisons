import ReverseSum

/-!
Finite factors for a ramified last change. Both support lines have
unnormalized indicators. At the matching cut both Fourier denominators
have been removed. The local reduction is in the manuscript.
-/
namespace LocalQuarter
open LocalDigit LocalReverse

-- Twice the initial Fourier column is constant, even after a
-- permutation fixing zero. The cocycle signs agree in the two slots.
def kernel (p q : F) : Int := if (times q (sq p)).2 then -1 else 1
def marked (a : F) (twist : F → F) (p q : F) (c : Bool) : Int :=
  (if c then (-1 : Int) else 1) * kernel p q * entry a (twist p) zero

theorem evenColumn (a r : F) : entry a r zero = 1 := by
  rcases a with ⟨x,y⟩
  rcases r with ⟨u,v⟩
  cases x <;> cases y <;> cases u <;> cases v <;> decide

theorem cancel (a b p q : F) (f g : F → F) (c : Bool) :
    marked a f p q c * marked b g p q c = 1 := by
  simp only [marked, evenColumn, kernel]
  generalize (times q (sq p)).2 = j
  cases j <;> cases c <;> decide

def matching (a b : F) (f g : F → F) (c : F → F → Bool) : Int :=
  all4 fun p => all4 fun q => marked a f p q (c p q) * marked b g p q (c p q)

theorem quarter (a b : F) (f g : F → F) (c : F → F → Bool) :
    matching a b f g c = 16 := by
  simp only [matching, cancel]
  rfl

-- From z E21 to the E12 line. The displacement is (p,r) (1,h²).
def hit (h p r z : F) : Prop :=
  p = zero ∧ times r (sq h) = zero ∧ add z r = zero
instance (h p r z : F) : Decidable (hit h p r z) := by
  unfold hit
  infer_instance

theorem nozero (h r : F) (hn : h ≠ zero) : times r (sq h) = zero ↔ r = zero := by
  rcases h with ⟨j,k⟩
  rcases r with ⟨u,v⟩
  revert hn
  cases j <;> cases k <;> cases u <;> cases v <;> decide

theorem origin (h p r z : F) (hn : h ≠ zero) :
    hit h p r z ↔ p = zero ∧ r = zero ∧ z = zero := by
  have ha (a : F) : add a zero = a := by
    rcases a with ⟨i,j⟩
    cases i <;> cases j <;> decide
  simp only [hit, nozero h r hn]
  by_cases hr : r = zero
  · simp [hr, ha]
  · simp [hr]

def sumLine (h p r : F) (m : F → Int) :=
  all4 fun z => if hit h p r z then m z else 0

theorem reduceLine (h p r : F) (hn : h ≠ zero)
    (m : F → Int) (hm : m zero = 1) :
    sumLine h p r m = if p = zero ∧ r = zero then 1 else 0 := by
  simp only [sumLine, all4, origin h p r _ hn, hm]
  by_cases hp : p = zero <;> by_cases hr : r = zero <;> simp [hp, hr, zero]

def detector (h : F) : Int :=
  all4 fun p => all4 fun r => sumLine h p r (fun _ => 1)

theorem detector_sum (h : F) (hn : h ≠ zero) : detector h = 1 := by
  simp only [detector, reduceLine h _ _ hn (fun _ => 1) rfl]
  decide

def other (h : F) (m : F → F → F → Int) : Int :=
  all4 fun x => all4 fun y => all4 fun r => sumLine h (times h r) r (m x y)

theorem other_sum (h : F) (hn : h ≠ zero) (m : F → F → F → Int)
    (hm : ∀ x y, m x y zero = 1) : other h m = 16 := by
  have only0 (r : F) : (times h r = zero ∧ r = zero) ↔ r = zero := by
    refine ⟨And.right, ?_⟩
    intro hr
    subst r
    rcases h with ⟨i,j⟩
    cases i <;> cases j <;> decide
  have aux (x y r : F) : sumLine h (times h r) r (m x y) =
      if r = zero then 1 else 0 := by
    rw [reduceLine h _ _ hn _ (hm x y)]
    simp only [only0]
  simp only [other, aux]
  decide

theorem signs : ((-1 : Int)^11) * (-1)^11 = 1 ∧ (-1 : Int)^6 = 1 ∧
    (-1 : Int)^3 = -1 ∧ (-1 : Int)^12 = 1 := by decide

-- Common denominator n. Cross-block lower symbols have shift 1-c.
theorem persistent (i n : Nat) (lo : n ≤ 4*i) (hi : 2*i ≤ n) :
    2*(n-i) ≥ n ∧ (2*i < n → 2*(n-i) > n) ∧ 4*(n-i) ≤ 3*n := by omega

#print axioms evenColumn
#print axioms cancel
#print axioms quarter
#print axioms nozero
#print axioms origin
#print axioms reduceLine
#print axioms detector_sum
#print axioms other_sum
#print axioms signs
#print axioms persistent
end LocalQuarter
