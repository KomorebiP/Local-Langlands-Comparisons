import Std

/-!
The finite scalar rule. The two Möbius inversions are evaluated for ranks
1, 2, 3, 4 and 8, hence at most one prime divides any gcd here.
The numerical theorem, the inertia-orbit interpretation, existence of a
matching map and the local converse and stability inputs are external.
-/

set_option autoImplicit false
namespace BinaryLL.BoundedRule

def torsionOne (q n j : Nat) : Nat :=
  if j = 0 then if n = 1 then q-1 else 0
  else
    let d := if n % 2 = 0 && j % 2 = 0 then 2
              else if n % 3 = 0 && j % 3 = 0 then 3 else 1
    (q-1)^2 * (q^(j-1) - if d = 1 then 0 else q^(j/d-1))

def exact (q n j u : Nat) : Nat :=
  if n % u = 0 && j % u = 0 then
    let base := fun b => torsionOne (q^b) (n/u) (j/u)
    (base u - if u = 1 then 0 else base (if u = 3 then 1 else u/2)) / u
  else 0

def families (q n j : Nat) : Nat :=
  ((List.range n).map fun i => exact q n j (i+1)).sum

def rows (q n : Nat) : List Nat :=
  (List.range n).map (families q n)

def columns (r j : Nat) : Nat :=
  ((List.range (r*j/4 + 1)).map (families 2 r)).sum

def budget (j : Nat) := columns 1 j + columns 2 j + columns 3 j + columns 4 j

set_option maxRecDepth 4096
set_option maxHeartbeats 2000000

theorem residual_counts :
    rows 2 8 = [30,1,5,4,73,16,98,64] ∧
    rows 4 4 = [60,9,135,144] ∧
    rows 16 2 = [120,225] ∧ rows 256 1 = [255] := by decide +kernel

theorem inventory :
    (rows 2 8).sum + (rows 4 4).sum + 3*(rows 16 2).sum + 30*(rows 256 1).sum =
      9324 := by decide +kernel

theorem column_counts :
    (List.range 8).map budget = [7,8,15,21,119,135,245,325] := by decide +kernel

theorem fixed_list : [columns 1 7,columns 2 7,columns 3 7,columns 4 7] =
    [2,11,48,264] := by decide +kernel

theorem cutoff (r j w : Nat) (h : j ≤ 7) (hw : w ≤ r*j/4) :
    w ≤ r*7/4 := by
  have h' := Nat.mul_le_mul_left r h
  omega

/-- On one fixed central-character and Swan block, values above the
cut are constant. Thus agreement with a matched entry on the restricted
tests already determines the entry, provided the full tests separate. -/
theorem unique_on_cut {P Y A : Type} (read : P → Y → A)
    (small : Y → Prop)
    (separate : ∀ x z, (∀ y, read x y = read z y) → x = z)
    (stable : ∀ y, ¬small y → ∀ x z, read x y = read z y)
    (x z : P) (same : ∀ y, small y → read x y = read z y) : x = z := by
  apply separate
  intro y
  by_cases h : small y
  · exact same y h
  · exact stable y h x z

end BinaryLL.BoundedRule
