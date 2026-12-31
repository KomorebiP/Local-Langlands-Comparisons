import Std

/-!
The degree-two boundary in rank eight with wild quartic residual over K.

External inputs: the prime-power count of inertial classes, its unramified
orbit interpretation, the Swan-one digit classification, and the residual
pair Swan numbers of Second-layer §§1–2. We use the induction formula for
pair Swan and the unramified twist rule for central phases. The results
below check the finite census and separation *within each inertial family*.
No comparison between an arithmetic and a split root is assumed or proved.
-/

set_option autoImplicit false
namespace BinaryLL.WildQuartic

/-- Torsion-one term T from s7q_checks.py, for the power-of-two ranks. -/
def primitiveCount (n w q : Nat) : Nat :=
  if w = 0 then (if n = 1 then q-1 else 0)
  else (q-1)^2 * (q^(w-1) - (if n%2 = 0 ∧ w%2 = 0 then q^(w/2-1) else 0))

/-- Rank four over the field of residue size four. At torsion t>1
subtract the fixed classes over the immediately preceding subfield. -/
def count (w t : Nat) : Nat :=
  if (t = 1 ∨ t = 2 ∨ t = 4) ∧ 4%t = 0 ∧ w%t = 0 then
    let all := primitiveCount (4/t) (w/t) (4^t)
    let fixed := if t = 1 then 0 else primitiveCount (4/t) (w/t) (4^(t/2))
    (all - fixed)/t
  else 0

theorem count_table :
    [0,1,2,3].map (fun w => (count w 1,count w 2,count w 4)) =
      [(0,0,60),(9,0,0),(27,108,0),(144,0,0)] := by decide +kernel

/-- Swan-one quadratic labels over the unramified quadratic extension of K.
Each coordinate is an exponent modulo 15. The first records the wild digit,
and the second a residue character. Frobenius and its inverse coincide here. -/
structure Quadratic where
  digit : Fin 15
  tame : Fin 15
  deriving Repr, DecidableEq

def frob (x : Quadratic) : Quadratic := ⟨4*x.digit, 4*x.tame⟩
def code (x : Quadratic) := 15*x.digit.val + x.tame.val
def repeated (x : Quadratic) : Bool := 4*x.digit == x.digit

theorem frob_square (x : Quadratic) : frob (frob x) = x := by
  have h : ∀ i : Fin 15, 4*(4*i) = i := by decide +kernel
  simp [frob, h]

theorem code_injective {x y : Quadratic} (h : code x = code y) : x = y := by
  obtain ⟨a,b⟩ := x
  obtain ⟨c,d⟩ := y
  dsimp [code] at h
  congr 1 <;> apply Fin.ext <;> omega

def quadraticLabels : List Quadratic :=
  (List.finRange 15).flatMap (fun a => (List.finRange 15).map (fun b => ⟨a,b⟩))

def quadraticReps := quadraticLabels.filter (fun x => code x < code (frob x))

theorem rep_iff (x : Quadratic) :
    x ∈ quadraticReps ↔ code x < code (frob x) := by
  have all : x ∈ quadraticLabels :=
    List.mem_flatMap.mpr ⟨x.digit, by simp, List.mem_map.mpr ⟨x.tame, by simp, rfl⟩⟩
  simp [quadraticReps, all]

theorem exactly_one (x : Quadratic) (regular : frob x ≠ x) :
    (x ∈ quadraticReps ∧ frob x ∉ quadraticReps) ∨
    (x ∉ quadraticReps ∧ frob x ∈ quadraticReps) := by
  have ne : code (frob x) ≠ code x := fun h => regular (code_injective h)
  simp only [rep_iff, frob_square]
  omega

theorem repetition_invariant (x : Quadratic) : repeated (frob x) = repeated x := by
  have h : ∀ i : Fin 15, (4*(4*i) == 4*i) = (4*i == i) := by decide +kernel
  exact h _

theorem descended_digit : ∀ i : Fin 15, 4*i = i ↔ i = 0 ∨ i = 5 ∨ i = 10 := by
  decide +kernel

set_option maxRecDepth 4096 in
theorem quadratic_census : quadraticReps.length = count 2 2 ∧
    (quadraticReps.filter repeated).length = 18 ∧
    (quadraticReps.filter (fun x => !repeated x)).length = 90 := by decide +kernel


private theorem pairs_unique (xs : List (Fin 15)) (nd : xs.Nodup) :
    (xs.flatMap (fun a => (List.finRange 15).map (fun b => Quadratic.mk a b))).Nodup := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    obtain ⟨notin, tail⟩ := List.nodup_cons.mp nd
    rw [List.flatMap_cons, List.nodup_append]
    refine ⟨?_, ih tail, ?_⟩
    · apply List.pairwise_map.mpr
      refine List.Pairwise.imp ?_ (List.nodup_finRange 15)
      intro x y ne eq
      exact ne (congrArg Quadratic.tame eq)
    · intro x hx y hy eq
      obtain ⟨b, _, hb⟩ := List.mem_map.mp hx
      obtain ⟨a', ha', rest⟩ := List.mem_flatMap.mp hy
      obtain ⟨b', _, hb'⟩ := List.mem_map.mp rest
      have same : a = a' := congrArg Quadratic.digit (hb.trans (eq.trans hb'.symm))
      exact notin (same.symm ▸ ha')

theorem quadratic_unique : quadraticReps.Nodup :=
  List.Pairwise.filter _ (pairs_unique _ (List.nodup_finRange 15))

/-- Independent fixed-pair model for torsion-one Swan two, using the
classification in R4-arithmetic §5. Here (i,j) denotes the unordered pair
of nonzero elements α^i, α^j of F₁₆, represented in increasing order. -/
def fixedPairs : List (Fin 15 × Fin 15) :=
  ((List.finRange 15).flatMap (fun i => (List.finRange 15).map (fun j => (i,j)))).filter
    (fun p => p.1 < p.2 &&
      ((4*p.1 == p.1 && 4*p.2 == p.2) || (4*p.1 == p.2 && 4*p.2 == p.1)))

/-- Polynomial-basis table for α⁴ = α + 1. -/
def powerTable : List Nat := [1,2,4,8,3,6,12,11,5,10,7,14,15,13,9]

def coefficient (p : Fin 15 × Fin 15) : Nat :=
  powerTable[p.1.val]'p.1.isLt ^^^ powerTable[p.2.val]'p.2.isLt

/- The three possible sums are 1, α⁵, α¹⁰. Each occurs three times.
The last factor three counts the tame twists over K. -/
set_option maxRecDepth 4096 in
theorem fixed_pair_count :
    fixedPairs.length = 9 ∧ fixedPairs.length * 3 = count 2 1 ∧
    [1,6,7].map (fun z => (fixedPairs.filter (fun p => coefficient p == z)).length)
      = [3,3,3] := by decide +kernel

/-- The five wild strata. In the two induced strata the K-self-twist
order is two and the F-self-twist order is four. -/
inductive Kind
  | one
  | twoTorsionOne
  | twoRepeated
  | twoFull
  | three
  deriving Repr, DecidableEq

def kinds : List Kind := [.one, .twoTorsionOne, .twoRepeated, .twoFull, .three]

def swan : Kind → Nat
  | .one => 1
  | .three => 3
  | _ => 2

def torsionK : Kind → Nat
  | .twoRepeated | .twoFull => 2
  | _ => 1

def torsionF (k : Kind) := 2 * torsionK k

def multiplicity : Kind → Nat
  | .twoRepeated => 2
  | _ => 1

def families : Kind → Nat
  | .one => count 1 1
  | .twoTorsionOne => count 2 1
  | .twoRepeated => (4-1)*((15-3)/2)
  | .twoFull => count 2 2 - (4-1)*((15-3)/2)
  | .three => count 3 1

def lifts (k : Kind) := 8 / torsionF k
def centered (k : Kind) := families k * lifts k

theorem census :
    kinds.map (fun k => (swan k, torsionK k, torsionF k, multiplicity k,
      families k, lifts k, centered k)) =
      [(1,1,2,1,9,4,36), (2,1,2,1,27,4,108), (2,2,4,2,18,2,36),
       (2,2,4,1,90,2,180), (3,1,2,1,144,4,576)] := by rfl

theorem totals :
    (kinds.map families).sum = 288 ∧ (kinds.map centered).sum = 936 ∧
    ((kinds.filter (fun k => torsionF k == 2)).map families).sum = 180 ∧
    ((kinds.filter (fun k => torsionF k == 4)).map families).sum = 108 ∧
    ((kinds.filter (fun k => multiplicity k == 1)).map families).sum = 270 ∧
    ((kinds.filter (fun k => multiplicity k == 2)).map families).sum = 18 := by
  decide +kernel

theorem account_for_tame :
    (kinds.map families).sum + count 0 4 = 348 ∧
    (kinds.map centered).sum + count 0 4 = 996 := by decide +kernel

/-- In the test induced from K there is one matching and one disjoint
digit sector. The latter has pair Swan 4m. Unramified induction doubles
the sum. The input residualPairSwan is Sw_K(R ⊗ P). -/
def pairExponent (m residualPairSwan : Nat) := 2 * (4*m + residualPairSwan)

/-- Tame residual line, thus a rank-two test over F. -/
def lineExponent (k : Kind) := pairExponent 1 (swan k)

/-- The contact data from Second-layer §§1–2 for Swan-one quadratic
tests over K. In the torsion-one Swan-two row the matching pair Swan
is three. For doubled wild classes it is two. The full induced row has
no descended label. In the unequal cases use the maximum of the breaks. -/
def quadraticSwan (k : Kind) (contact : Bool) : Nat :=
  match k with
  | .one => 4
  | .twoTorsionOne => if contact then 3 else 4
  | .twoRepeated => if contact then 2 else 4
  | .twoFull => 4
  | .three => 6

def quadraticExponent (k : Kind) (contact : Bool) :=
  pairExponent 2 (quadraticSwan k contact)

theorem exponent_table :
    kinds.map (fun k => (lineExponent k,quadraticExponent k false,quadraticExponent k true)) =
      [(10,24,24),(12,24,22),(12,24,20),(12,24,24),(14,28,28)] := by rfl

/-- Exponents are measured in eighth roots. Twist indices range over
all natural numbers. They represent the same centered lift exactly
when they agree modulo the number of lifts of that family. -/
def phase (exponent shift : Nat) := (exponent * shift) % 8

def Separates (k : Kind) (e : Nat) : Prop :=
  ∀ i j : Nat, phase e i = phase e j ↔ i % lifts k = j % lifts k

/-- The rank-two test loses precisely one bit in the torsion-one,
Swan-two stratum. -/
theorem line_classes (k : Kind) (i j : Nat) :
    phase (lineExponent k) i = phase (lineExponent k) j ↔
      i % (if swan k = 2 then 2 else 4) = j % (if swan k = 2 then 2 else 4) := by
  cases k <;> simp [phase,lineExponent,pairExponent,swan] <;> omega

theorem line_separates (k : Kind) : Separates k (lineExponent k) ↔ k ≠ .twoTorsionOne := by
  constructor
  · intro h eq
    subst k
    have same := (h 0 2).mp (by decide)
    exact (by decide : ¬ 0 % lifts .twoTorsionOne = 2 % lifts .twoTorsionOne) same
  · intro ne i j
    rw [line_classes]
    cases k <;> first | contradiction | rfl

theorem line_obstruction :
    0 < lifts .twoTorsionOne ∧ 2 < lifts .twoTorsionOne ∧
    phase (lineExponent .twoTorsionOne) 0 = phase (lineExponent .twoTorsionOne) 2 ∧
    phase (quadraticExponent .twoTorsionOne false) 0 =
      phase (quadraticExponent .twoTorsionOne false) 2 ∧
    phase (quadraticExponent .twoTorsionOne true) 0 ≠
      phase (quadraticExponent .twoTorsionOne true) 2 := by decide

/-- Every test in the displayed table respects the stabilizer of the
large row. This direction is needed even for nonseparating probes. -/
theorem quadratic_well_defined (k : Kind) (contact : Bool) (i j : Nat)
    (eq : i % lifts k = j % lifts k) :
    phase (quadraticExponent k contact) i = phase (quadraticExponent k contact) j := by
  cases k <;> cases contact <;>
    simp [lifts,torsionF,torsionK,quadraticExponent,quadraticSwan,pairExponent,phase] at * <;>
    omega

theorem quadratic_separates (k : Kind) (contact : Bool) :
    Separates k (quadraticExponent k contact) ↔
    contact = true ∧ (k = .twoTorsionOne ∨ k = .twoRepeated) := by
  constructor
  · intro h
    have witness := (h 0 (if k = .three then 2 else 1)).mp
    cases k <;> cases contact <;>
      simp [lifts,torsionF,torsionK,quadraticExponent,quadraticSwan,pairExponent,phase] at *
  · rintro ⟨hc, hk⟩ i j
    subst contact
    rcases hk with h | h <;> subst k <;>
      simp [lifts,torsionF,torsionK,quadraticExponent,quadraticSwan,pairExponent,phase] <;>
      omega

/-- Choose the coincident quadratic test only in the exceptional stratum. -/
def chosen (k : Kind) :=
  if k = .twoTorsionOne then quadraticExponent k true else lineExponent k

theorem chosen_separates (k : Kind) : Separates k (chosen k) := by
  unfold chosen
  split
  · next eq => exact (quadratic_separates k true).mpr ⟨rfl, Or.inl eq⟩
  · next ne => exact (line_separates k).mpr ne

theorem centered_injective {k : Kind} {i j : Nat}
    (hi : i < lifts k) (hj : j < lifts k)
    (eq : phase (chosen k) i = phase (chosen k) j) : i = j := by
  have e := (chosen_separates k i j).mp eq
  rwa [Nat.mod_eq_of_lt hi, Nat.mod_eq_of_lt hj] at e

/-- A non-adaptive panel. Label the three quadratic tests by Fin 3.
The input a gives the contact label when one exists and is immaterial
on rows where the quadratic Swan is independent of contact. -/
def panel (k : Kind) (a : Fin 3) (i : Nat) : Nat × (Fin 3 → Nat) :=
  (phase (lineExponent k) i, fun b => phase (quadraticExponent k (a == b)) i)

theorem panel_iff (k : Kind) (a : Fin 3) (i j : Nat) :
    panel k a i = panel k a j ↔ i % lifts k = j % lifts k := by
  constructor
  · intro eq
    apply (chosen_separates k i j).mp
    unfold chosen
    split
    · have contact := congrFun (congrArg Prod.snd eq) a
      simpa [panel] using contact
    · exact congrArg Prod.fst eq
  · intro same
    have line : phase (lineExponent k) i = phase (lineExponent k) j := by
      rw [line_classes]
      cases k <;> simp [swan,lifts,torsionF,torsionK] at * <;> omega
    unfold panel
    rw [line]
    exact congrArg (Prod.mk _) (funext (fun _ => quadratic_well_defined k _ i j same))

theorem separated_counts :
    ((kinds.filter (fun k => k != .twoTorsionOne)).map families).sum = 261 ∧
    ((kinds.filter (fun k => k != .twoTorsionOne)).map centered).sum = 828 ∧
    families .twoTorsionOne = 27 ∧ centered .twoTorsionOne = 108 := by decide +kernel


/-- The critical residual Swan bound [8/3,4) forces the odd exponent
used above. The representation-theoretic proof of this bound is external. -/
theorem swan_two_contact {r : Nat} (below : r < 4) (above : 8 ≤ 3*r) :
    r = 3 ∧ pairExponent 2 r = 22 := by unfold pairExponent; omega

/-- An explicit inverse for the phase difference from a fixed reference
lift. Its input is the exponent of that ratio in eighth roots, not an
absolute phase of the unshifted representation. -/
def readShift (k : Kind) (p : Nat) : Nat :=
  match k with
  | .one => p / 2
  | .twoTorsionOne | .three => (3 * (p/2)) % 4
  | .twoRepeated | .twoFull => p / 4

theorem recover_shift (k : Kind) (i : Nat) :
    readShift k (phase (chosen k) i) = i % lifts k := by
  cases k <;>
    simp [readShift,phase,chosen,lineExponent,swan,quadraticExponent,
      quadraticSwan,pairExponent,lifts,torsionF,torsionK] <;> omega

end BinaryLL.WildQuartic

