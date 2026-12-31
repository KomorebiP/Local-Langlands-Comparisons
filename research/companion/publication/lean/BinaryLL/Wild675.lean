import Std

/-!
Degree-four leading digits with a Swan-one quadratic residual.
This file treats only the finite labels and Frobenius orbits.
Encoding a quadratic parameter by a nonzero coefficient and a residual
character, and the absence of further local invariants, are external inputs.
-/

set_option autoImplicit false
namespace BinaryLL.Wild675

abbrev K := Fin 16
abbrev Exp := Fin 15

/-- Bit i is the coefficient of α^i in the polynomial basis.
Addition in characteristic two is xor. -/
def plus (x y : K) : K := ⟨(x.val ^^^ y.val) % 16, by omega⟩

/-- Multiplication by α, reducing by α⁴ + α + 1 (mask 19). -/
def step (x : K) : K :=
  let t := 2*x.val
  ⟨(if t < 16 then t else t ^^^ 19) % 16, by omega⟩

def mul (x y : K) : K :=
  let x₁ := step x
  let x₂ := step x₁
  let x₃ := step x₂
  let term (i : Nat) (z : K) := if y.val.testBit i then z else 0
  plus (plus (term 0 x) (term 1 x₁)) (plus (term 2 x₂) (term 3 x₃))

def alpha : K := 2

def alphaPow : Nat → K
  | 0 => 1
  | i+1 => step (alphaPow i)

def digit (i : Exp) := alphaPow i.val

theorem defining_relation : alphaPow 4 = plus alpha 1 := by rfl
theorem zero_products : ∀ x : K, mul x 0 = 0 ∧ mul 0 x = 0 := by decide +kernel
theorem mul_alpha : ∀ x : K, mul x alpha = step x := by decide +kernel
theorem period : alphaPow 15 = 1 := by rfl

theorem power_table :
    (List.range 15).map alphaPow = [1,2,4,8,3,6,12,11,5,10,7,14,15,13,9] := by
  decide +kernel

theorem digit_nonzero : ∀ i : Exp, digit i ≠ 0 := by decide +kernel
theorem digit_injective : ∀ i j : Exp, digit i = digit j → i = j := by decide +kernel
theorem digit_surjective : ∀ x : K, x ≠ 0 → ∃ i : Exp, digit i = x := by decide +kernel

theorem mul_powers : ∀ i j : Exp, mul (digit i) (digit j) = digit (i+j) := by
  decide +kernel

/-- Frobenius on a field-element exponent, and on a character exponent.
The conjugate character is precomposed by inverse Frobenius. -/
def frob (k : Fin 4) (i : Exp) : Exp := i * (2 : Exp) ^ k.val
def dual (k : Fin 4) (i : Exp) : Exp := frob (-k) i

theorem square : ∀ i : Exp, mul (digit i) (digit i) = digit (frob 1 i) := by
  decide +kernel

theorem char_action : ∀ k : Fin 4, ∀ i j : Exp,
    dual k j * i = j * frob (-k) i := by decide +kernel

theorem frob_zero : ∀ i : Exp, frob 0 i = i := by decide +kernel
theorem dual_zero : ∀ i : Exp, dual 0 i = i := by decide +kernel

theorem frob_add : ∀ k l : Fin 4, ∀ i : Exp,
    frob k (frob l i) = frob (k+l) i := by decide +kernel

theorem dual_add : ∀ k l : Fin 4, ∀ i : Exp,
    dual k (dual l i) = dual (k+l) i := by decide +kernel

/-- In a cyclic action of order four, not fixed by the square means
the orbit has length four. -/
def Full (i : Exp) : Prop := frob 2 i ≠ i

def rep (r : Fin 3) : Exp :=
  match r.val with
  | 0 => 1
  | 1 => 3
  | _ => 7

theorem representative_values : digit (rep 0) = 2 ∧ digit (rep 1) = 8 ∧
    digit (rep 2) = 11 := by decide +kernel

theorem rep_full : ∀ r : Fin 3, Full (rep r) := by unfold Full; decide +kernel

theorem full_iff : ∀ i : Exp, Full i ↔ i ≠ 0 ∧ i ≠ 5 ∧ i ≠ 10 := by
  unfold Full
  decide +kernel

theorem free : ∀ i : Exp, Full i → ∀ k l : Fin 4, frob k i = frob l i → k = l := by
  unfold Full
  decide +kernel

theorem rep_exists : ∀ i : Exp, Full i → ∃ k : Fin 4, ∃ r : Fin 3, frob k i = rep r := by
  unfold Full
  decide +kernel

theorem rep_unique : ∀ k : Fin 4, ∀ r s : Fin 3,
    frob k (rep r) = rep s → k = 0 ∧ r = s := by decide +kernel

/-- The first two fields are exponents of the leading digit and the
Swan-one coefficient in K×. The third describes the value of the
residual determinant at α in a fixed cyclic group of fifteenth roots. -/
structure Label where
  lead : Exp
  swan : Exp
  tame : Exp
  deriving Repr, DecidableEq

def act (k : Fin 4) (x : Label) : Label :=
  ⟨frob k x.lead, frob k x.swan, dual k x.tame⟩

def Conjugate (x y : Label) : Prop := ∃ k : Fin 4, act k x = y

theorem act_zero (x : Label) : act 0 x = x := by
  simp [act, frob_zero, dual_zero]

theorem act_add (k l : Fin 4) (x : Label) : act k (act l x) = act (k+l) x := by
  simp [act, frob_add, dual_add]

theorem conjugate_refl (x : Label) : Conjugate x x := ⟨0, act_zero _⟩

theorem conjugate_symm {x y : Label} (h : Conjugate x y) : Conjugate y x := by
  obtain ⟨k, eq⟩ := h
  have neg : ∀ t : Fin 4, -t + t = 0 := by decide
  exact ⟨-k, by rw [← eq, act_add, neg, act_zero]⟩

theorem conjugate_trans {x y z : Label} (h : Conjugate x y) (g : Conjugate y z) :
    Conjugate x z := by
  obtain ⟨k, eq⟩ := h
  obtain ⟨l, eq'⟩ := g
  exact ⟨l+k, by rw [← act_add, eq, eq']⟩

/-- The action is free on all relevant triples, even when the other
two entries both have nontrivial stabilizers. -/
theorem four_distinct (x : Label) (full : Full x.lead) {k l : Fin 4}
    (h : act k x = act l x) : k = l :=
  free _ full k l (congrArg Label.lead h)

/-- Row 225r + 15s + j. The two residual labels remain independent. -/
def row (n : Fin 675) : Label :=
  ⟨rep ⟨n.val / 225, by omega⟩, ⟨n.val / 15 % 15, by omega⟩,
    ⟨n.val % 15, by omega⟩⟩

def index (r : Fin 3) (s j : Exp) : Fin 675 :=
  ⟨225*r.val + 15*s.val + j.val, by omega⟩

theorem row_index (r : Fin 3) (s j : Exp) : row (index r s j) = ⟨rep r,s,j⟩ := by
  unfold row index
  congr 1
  · apply congrArg rep
    apply Fin.ext
    dsimp
    omega
  · apply Fin.ext
    dsimp
    omega
  · apply Fin.ext
    dsimp
    omega

theorem index_row (n : Fin 675) :
    index ⟨n.val / 225, by omega⟩ (row n).swan (row n).tame = n := by
  apply Fin.ext
  dsimp [index, row]
  omega

theorem row_full (n : Fin 675) : Full (row n).lead := rep_full _

theorem covers (x : Label) (h : Full x.lead) :
    ∃ n : Fin 675, Conjugate x (row n) := by
  obtain ⟨k, r, hk⟩ := rep_exists _ h
  refine ⟨index r (frob k x.swan) (dual k x.tame), k, ?_⟩
  rw [row_index]
  simp [act, hk]

/-- No two rows are conjugate, and the conjugating index is forced. -/
theorem rigid (m n : Fin 675) (k : Fin 4) (eq : act k (row m) = row n) :
    k = 0 ∧ m = n := by
  let r : Fin 3 := ⟨m.val / 225, by omega⟩
  let s : Fin 3 := ⟨n.val / 225, by omega⟩
  obtain ⟨hk, hrs⟩ := rep_unique k r s (congrArg Label.lead eq)
  rw [hk, act_zero] at eq
  refine ⟨hk, ?_⟩
  calc
    m = index r (row m).swan (row m).tame := (index_row m).symm
    _ = index s (row n).swan (row n).tame := by rw [eq, hrs]
    _ = n := index_row n

theorem row_unique {m n : Fin 675} (h : Conjugate (row m) (row n)) : m = n := by
  obtain ⟨k,hk⟩ := h
  exact (rigid m n k hk).2

/-- The normalization gives exactly one representative and one transport
of the two residual labels. -/
theorem unique_representative (x : Label) (h : Full x.lead) :
    ∃ n : Fin 675, ∃ k : Fin 4, act k x = row n ∧
      ∀ n' : Fin 675, ∀ k' : Fin 4, act k' x = row n' → n' = n ∧ k' = k := by
  obtain ⟨n,k,eq⟩ := covers x h
  refine ⟨n,k,eq,?_⟩
  intro n' k' eq'
  have same : n' = n := row_unique
    (conjugate_trans (conjugate_symm (show Conjugate x (row n') from ⟨k',eq'⟩)) ⟨k,eq⟩)
  rw [same] at eq'
  exact ⟨same, four_distinct x h (eq'.trans eq.symm)⟩

def rows : List Label := (List.finRange 675).map row

theorem count : rows.length = 675 := by simp [rows]

theorem covered (x : Label) (h : Full x.lead) : ∃ y ∈ rows, Conjugate x y := by
  obtain ⟨n,hn⟩ := covers x h
  exact ⟨row n,List.mem_map.mpr ⟨n, by simp, rfl⟩,hn⟩


theorem pairwise_nonconjugate : rows.Pairwise (fun x y => ¬Conjugate x y) := by
  unfold rows
  apply List.pairwise_map.mpr
  exact List.Pairwise.imp (fun hne h => hne (row_unique h)) (List.nodup_finRange 675)

theorem no_duplicates : rows.Nodup := by
  apply List.nodup_iff_pairwise_ne.mpr
  refine List.Pairwise.imp ?_ pairwise_nonconjugate
  intro x y h eq
  subst y
  exact h (conjugate_refl x)

theorem coverage_iff (x : Label) : (∃ y ∈ rows, Conjugate x y) ↔ Full x.lead := by
  refine ⟨?_, covered x⟩
  rintro ⟨y,hy,k,hk⟩
  obtain ⟨n,_,hn⟩ := List.mem_map.mp hy
  rw [← hn] at hk
  have heq := congrArg Label.lead hk
  change frob k x.lead = (row n).lead at heq
  intro bad
  apply row_full n
  rw [← heq, frob_add, show (2 : Fin 4) + k = k + 2 by
    exact (by decide : ∀ i : Fin 4, 2+i = i+2) k, ← frob_add, bad]

/-- The fourth-power test on the actual four-bit field element. -/
def squareK (x : K) : K := mul x x

theorem full_digit (i : Exp) : Full i ↔ squareK (squareK (digit i)) ≠ digit i := by
  unfold squareK
  rw [square, square, frob_add]
  change frob 2 i ≠ i ↔ digit (frob 2 i) ≠ digit i
  exact ⟨fun h e => h (digit_injective _ _ e), fun h e => h (congrArg digit e)⟩

/-- Coverage starting from field labels instead of their discrete-log indices. -/
theorem field_coverage (d s : K) (j : Exp)
    (regular : squareK (squareK d) ≠ d) (nonzero : s ≠ 0) :
    ∃ i t : Exp, digit i = d ∧ digit t = s ∧
      ∃ n : Fin 675, Conjugate ⟨i,t,j⟩ (row n) := by
  have d0 : d ≠ 0 := by intro eq; subst d; exact regular rfl
  obtain ⟨i,hi⟩ := digit_surjective _ d0
  obtain ⟨t,ht⟩ := digit_surjective _ nonzero
  refine ⟨i,t,hi,ht,covers _ ?_⟩
  exact (full_digit i).mpr (by rw [hi]; exact regular)

end BinaryLL.Wild675

