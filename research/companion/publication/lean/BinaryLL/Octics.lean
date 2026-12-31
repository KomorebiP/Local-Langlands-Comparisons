import BinaryLL.Jet

/-!
Binary monic unit polynomials of degree eight, encoded by the bits of a
natural number. Bit i is the coefficient of T^i. The polynomial inventory
and the 255 labels over each polynomial are separate finite calculations.
-/

set_option autoImplicit false
namespace BinaryLL.Octics
open Lean.Grind

/-- All degree-eight binary monic polynomials of constant term one. -/
def candidates : List Nat := (List.range 128).map (fun i => 257 + 2*i)

theorem candidate_iff (m : Nat) :
    m ∈ candidates ↔ 256 ≤ m ∧ m < 512 ∧ m % 2 = 1 := by
  unfold candidates
  rw [List.mem_map]
  constructor
  · rintro ⟨i, hi, eq⟩
    rw [List.mem_range] at hi
    omega
  · intro h
    exact ⟨(m-257)/2, List.mem_range.mpr (by omega), by omega⟩

/-- All possible positive-degree monic unit divisors through degree four. -/
def divisors : List Nat := (List.range 15).map (fun i => 3 + 2*i)

theorem divisor_iff (d : Nat) :
    d ∈ divisors ↔ 2 ≤ d ∧ d < 32 ∧ d % 2 = 1 := by
  unfold divisors
  rw [List.mem_map]
  constructor
  · rintro ⟨i, hi, eq⟩
    rw [List.mem_range] at hi
    omega
  · intro h
    exact ⟨(d-3)/2, List.mem_range.mpr (by omega), by omega⟩

/-- Degree on the divisor range 2 ≤ d < 32. -/
def deg (d : Nat) : Nat :=
  if d < 4 then 1 else if d < 8 then 2 else if d < 16 then 3 else 4

/-- Starting with the top still-possible power, cancel its coefficient by
subtracting a shifted divisor. Subtraction is xor in characteristic two. -/
def divideSteps (d k : Nat) : Nat → Nat → Nat
  | 0, m => m
  | i+1, m =>
      let m' := if m.testBit (k+i) then m ^^^ (d <<< i) else m
      divideSteps d k i m'

def remainder (m d : Nat) := divideSteps d (deg d) (9-deg d) m

def passes (m : Nat) : Bool := divisors.all (fun d => remainder m d != 0)

def masks : List Nat :=
  [283,285,299,301,313,319,333,351,355,357,361,369,375,379,391,
   395,397,415,419,425,433,445,451,463,471,477,487,499,501,505]

set_option maxRecDepth 4096 in
set_option maxHeartbeats 2000000 in
theorem inventory : candidates.filter passes = masks := by decide +kernel

theorem mask_iff (m : Nat) :
    m ∈ masks ↔ (256 ≤ m ∧ m < 512 ∧ m % 2 = 1) ∧
      ∀ d, 2 ≤ d → d < 32 → d % 2 = 1 → remainder m d ≠ 0 := by
  rw [← inventory, List.mem_filter, candidate_iff]
  unfold passes
  simp only [List.all_eq_true, divisor_iff, bne_iff_ne]
  constructor
  · exact fun h => ⟨h.1, fun d lo hi odd => h.2 d ⟨lo,hi,odd⟩⟩
  · exact fun h => ⟨h.1, fun d hd => h.2 d hd.1 hd.2.1 hd.2.2⟩

theorem mask_count : masks.length = 30 := by rfl
theorem mask_unique : masks.Nodup := by decide

/-- Independent multiplication check. Take the low n bits of q and add
the corresponding shifted copies of d without carries. -/
def carryless (d q : Nat) : Nat → Nat
  | 0 => 0
  | n+1 => carryless d q n ^^^ (if q.testBit n then d <<< n else 0)

/-- Complementary degree 8 - deg d, with both end coefficients one. -/
def cofactors (d : Nat) : List Nat :=
  let t := 2 ^ (7 - deg d)
  (List.range t).map (fun i => 2*t + 1 + 2*i)

theorem cofactor_iff (d q : Nat) :
    q ∈ cofactors d ↔
      2 ^ (8-deg d) ≤ q ∧ q < 2 ^ (9-deg d) ∧ q % 2 = 1 := by
  have bound : deg d ≤ 4 := by unfold deg; repeat' first | omega | split
  have pow₁ : 2 ^ (8-deg d) = 2 * 2 ^ (7-deg d) := by
    rw [show 8-deg d = 7-deg d+1 by omega, Nat.pow_succ, Nat.mul_comm]
  have pow₂ : 2 ^ (9-deg d) = 2 * 2 ^ (8-deg d) := by
    rw [show 9-deg d = 8-deg d+1 by omega, Nat.pow_succ, Nat.mul_comm]
  rw [pow₂,pow₁]
  unfold cofactors
  dsimp only
  rw [List.mem_map]
  constructor
  · rintro ⟨i, hi, eq⟩
    rw [List.mem_range] at hi
    omega
  · intro h
    exact ⟨(q-(2 * 2^(7-deg d)+1))/2, List.mem_range.mpr (by omega), by omega⟩

def products : List Nat :=
  divisors.flatMap (fun d => (cofactors d).map (fun q => carryless d q 8))

theorem product_iff (m : Nat) :
    m ∈ products ↔ ∃ d q, (2 ≤ d ∧ d < 32 ∧ d % 2 = 1) ∧
      (2^(8-deg d) ≤ q ∧ q < 2^(9-deg d) ∧ q % 2 = 1) ∧ carryless d q 8 = m := by
  unfold products
  simp only [List.mem_flatMap, List.mem_map, divisor_iff, cofactor_iff]
  constructor
  · rintro ⟨d, hd, q, hq, hm⟩
    exact ⟨d,q,hd,hq,hm⟩
  · rintro ⟨d, q, hd, hq, hm⟩
    exact ⟨d,hd,q,hq,hm⟩

set_option maxRecDepth 4096 in
set_option maxHeartbeats 3000000 in
theorem product_inventory :
    candidates.filter (fun m => !products.contains m) = masks := by decide +kernel

theorem no_factor_iff (m : Nat) :
    m ∈ masks ↔ (256 ≤ m ∧ m < 512 ∧ m % 2 = 1) ∧
      ¬ ∃ d q, (2 ≤ d ∧ d < 32 ∧ d % 2 = 1) ∧
        (2^(8-deg d) ≤ q ∧ q < 2^(9-deg d) ∧ q % 2 = 1) ∧ carryless d q 8 = m := by
  rw [← product_inventory, List.mem_filter, candidate_iff, ← product_iff]
  simp

/-- A row is identified by a mask and a residue-character exponent
in the fixed range 0,...,254. -/
def block (m : Nat) : List (Nat × Nat) :=
  (List.range 255).map (fun j => (m,j))

def rows : List (Nat × Nat) := masks.flatMap block

theorem block_count (m : Nat) : (block m).length = 255 := by
  simp [block]

theorem block_iff (m d j : Nat) : (d,j) ∈ block m ↔ d = m ∧ j < 255 := by
  unfold block
  rw [List.mem_map]
  constructor
  · rintro ⟨k,hk,eq⟩
    obtain ⟨a,b⟩ := Prod.mk.inj eq
    exact ⟨a.symm,b ▸ List.mem_range.mp hk⟩
  · rintro ⟨eq,hj⟩
    subst d
    exact ⟨j,List.mem_range.mpr hj,rfl⟩

theorem row_iff (m j : Nat) : (m,j) ∈ rows ↔ m ∈ masks ∧ j < 255 := by
  unfold rows
  simp only [List.mem_flatMap, block_iff]
  constructor
  · rintro ⟨d, hd, eq, h⟩
    exact ⟨eq.symm ▸ hd,h⟩
  · exact fun h => ⟨m,h.1,rfl,h.2⟩

theorem coverage (m j : Nat) :
    (m,j) ∈ rows ↔ (256 ≤ m ∧ m < 512 ∧ m % 2 = 1) ∧
      (∀ d, 2 ≤ d → d < 32 → d % 2 = 1 → remainder m d ≠ 0) ∧ j < 255 := by
  rw [row_iff, mask_iff, and_assoc]

private theorem tag_nodup (m : Nat) (js : List Nat) (nd : js.Nodup) :
    (js.map (fun j => (m,j))).Nodup := by
  induction js with
  | nil => simp
  | cons j js ih =>
    obtain ⟨no, nd'⟩ := List.nodup_cons.mp nd
    rw [List.map_cons, List.nodup_cons]
    exact ⟨by simpa using no, ih nd'⟩

theorem block_unique (m : Nat) : (block m).Nodup :=
  tag_nodup m _ List.nodup_range

private theorem blocks_unique (ms : List Nat) (nd : ms.Nodup) :
    (ms.flatMap block).Nodup := by
  induction ms with
  | nil => simp
  | cons m ms ih =>
    obtain ⟨no, nd'⟩ := List.nodup_cons.mp nd
    rw [List.flatMap_cons, List.nodup_append]
    refine ⟨block_unique m, ih nd', ?_⟩
    rintro ⟨d,j⟩ hx y hy eq
    subst y
    obtain ⟨m', hm', hy'⟩ := List.mem_flatMap.mp hy
    have e := (block_iff m d j).mp hx
    have e' := (block_iff m' d j).mp hy'
    have same := e'.1.symm.trans e.1
    exact no (same ▸ hm')

theorem row_unique : rows.Nodup := blocks_unique masks mask_unique

private theorem blocks_length (ms : List Nat) :
    (ms.flatMap block).length = ms.length * 255 := by
  induction ms with
  | nil => rfl
  | cons m ms ih =>
    rw [List.flatMap_cons, List.length_append, block_count, ih,
      List.length_cons, Nat.succ_mul, Nat.add_comm]

theorem row_count : rows.length = 7650 := by
  unfold rows
  rw [blocks_length, mask_count]

/-- Reduction of the unit polynomial modulo T⁶. Bit zero is known to
be one on the inventory and is implicit in the Jet representation. -/
def low (m : Nat) : Jet.Unit6 :=
  ⟨m.testBit 1, m.testBit 2, m.testBit 3, m.testBit 4, m.testBit 5⟩

def exponents (m : Nat) : Nat × Nat × Nat :=
  (Jet.u (low m), Jet.v (low m), Jet.w (low m))

/-- Explicit exponent triples in the displayed mask order. -/
theorem exponent_table : masks.map exponents =
  [(1,1,0),(6,1,1),(5,1,0),(2,1,0),(4,1,1),(7,0,0),
   (2,1,1),(7,0,1),(1,0,1),(2,0,1),(0,1,1),(4,0,1),
   (3,1,0),(1,1,1),(7,1,0),(5,1,1),(2,1,1),(7,0,1),
   (1,0,1),(0,1,1),(4,0,1),(6,1,0),(1,0,0),(3,0,0),
   (3,1,1),(6,1,1),(7,1,1),(5,0,0),(6,0,1),(4,1,1)] := by decide +kernel

theorem exponent_bounds (m : Nat) :
    (exponents m).1 < 8 ∧ (exponents m).2.1 < 2 ∧ (exponents m).2.2 < 2 :=
  Jet.coordinate_bounds (low m)

theorem exponent_recovery (m : Nat) :
    Jet.build (exponents m).1 (exponents m).2.1 (exponents m).2.2 = low m :=
  Jet.reconstruct (low m)

theorem probe_formula {F : Type} [Semiring F] {H : Jet.Unit6 → F}
    (h : Jet.Normalized H) (m : Nat) :
    H (low m) = H Jet.g₁ ^ (exponents m).1 *
      (H Jet.g₁ * H Jet.q) ^ (exponents m).2.1 * H Jet.g₅ ^ (exponents m).2.2 :=
  Jet.probe_formula h (low m)

/-- The same reconstruction applies to the bit mask in every listed row,
independently of its residual label. -/
theorem all_rows {F : Type} [Semiring F] {H : Jet.Unit6 → F}
    (h : Jet.Normalized H) :
    ∀ z ∈ rows, H (low z.1) = H Jet.g₁ ^ (exponents z.1).1 *
      (H Jet.g₁ * H Jet.q) ^ (exponents z.1).2.1 * H Jet.g₅ ^ (exponents z.1).2.2 :=
  fun z _ => probe_formula h z.1

end BinaryLL.Octics

