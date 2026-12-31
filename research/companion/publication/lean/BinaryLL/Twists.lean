import Std

/-!
Finite cancellation for the normalized Tate sums of S7q-twists, §§4–5.

The coefficient field is arbitrary. The labels A, D and B describe, respectively,
units modulo U^r, the remaining digits U^r/U^l, and the additive increments
U^l/U^(c+1). The two charts may have completely different base phases.
All arithmetic inputs about the local fields are explicit assumptions.
-/

set_option autoImplicit false

namespace BinaryLL.Twists
open Lean.Grind

/-- Depth bookkeeping. The different is encoded without subtraction. -/
theorem cutoffs {a m e d b : Nat} (am : a ≤ m) (bp : 0 < b)
    (diff : b + 1 + d = e * (a + 1)) :
    let c := b + e * (m - a)
    let j := e * (m - a) + 1
    let l := max j b
    let r := min j b
    c + 1 + d = e * (m + 1) ∧ l + r = c + 1 ∧ c + 1 ≤ 2 * l ∧
    1 ≤ r ∧ r ≤ b ∧ b ≤ l ∧ j ≤ l ∧ (r = b ∨ (r = j ∧ j < b)) := by
  have hm : e * (m + 1) = e * (a + 1) + e * (m - a) := by
    rw [← Nat.mul_add, show a + 1 + (m - a) = m + 1 by omega]
  dsimp
  omega

/-- Precision gained by a positive elementary sum in the norm expansion. -/
theorem norm_precision {a m i : Nat} (am : a ≤ m) (ip : 1 ≤ i) :
    m + 1 ≤ a + 1 + i * (m - a) := by
  have h := Nat.mul_le_mul_right (m - a) ip
  rw [Nat.one_mul] at h
  omega

/-! The integral-polynomial step in §4. The relation on the prime module
captures one more digit than the relation on ordinary integral coefficients.
Integer coefficients may be included as factors of monomials. -/
section Precision
variable {I R S : Type} [CommRing R] [CommRing S]

/-- The rules abstract the matched truncated ring and its prime module.
Only multiplication of a marked element by an ordinary one is required. -/
structure Precision (R S : Type) [CommRing R] [CommRing S] where
  ordinary : R → S → Prop
  marked : R → S → Prop
  one : ordinary 1 1
  zero : marked 0 0
  times : ∀ {x y x' y'}, ordinary x x' → ordinary y y' → ordinary (x*y) (x'*y')
  act : ∀ {x y x' y'}, marked x x' → ordinary y y' → marked (x*y) (x'*y')
  plus : ∀ {x y x' y'}, marked x x' → marked y y' → marked (x+y) (x'+y')

/-- Commutative monomial indexed by a list of factors, with repetitions. -/
def monomial (x : I → R) (w : List I) : R :=
  w.foldr (fun i v => x i * v) 1

/-- Evaluation of an expanded polynomial. -/
def polynomial (x : I → R) (p : List (List I)) : R :=
  p.foldr (fun w v => monomial x w + v) 0

variable (T : Precision R S) (x : I → R) (y : I → S)

theorem monomial_ordinary (inputs : ∀ i, T.ordinary (x i) (y i)) (w : List I) :
    T.ordinary (monomial x w) (monomial y w) := by
  induction w with
  | nil => exact T.one
  | cons i _ ih => exact T.times (inputs i) ih

theorem monomial_marked (inputs : ∀ i, T.ordinary (x i) (y i))
    (w : List I) (hit : ∃ i ∈ w, T.marked (x i) (y i)) :
    T.marked (monomial x w) (monomial y w) := by
  induction w with
  | nil => simp at hit
  | cons i w ih =>
    obtain ⟨k, hk, mk⟩ := hit
    change T.marked (x i * monomial x w) (y i * monomial y w)
    rcases List.mem_cons.mp hk with eq | inside
    · subst k
      exact T.act mk (monomial_ordinary T x y inputs w)
    · rw [CommSemiring.mul_comm (x i), CommSemiring.mul_comm (y i)]
      exact T.act (ih ⟨k, inside, mk⟩) (inputs i)

/-- A polynomial retains the extra digit whenever each monomial has one
matched prime-module factor. Identifying the requisite marked factors for
the chosen integral trace or elementary-sum polynomial is a separate input. -/
theorem extra_digit (inputs : ∀ i, T.ordinary (x i) (y i))
    (p : List (List I)) (hits : ∀ w ∈ p, ∃ i ∈ w, T.marked (x i) (y i)) :
    T.marked (polynomial x p) (polynomial y p) := by
  induction p with
  | nil => exact T.zero
  | cons w p ih =>
    exact T.plus (monomial_marked T x y inputs w (hits w (by simp)))
      (ih (fun v hv => hits v (by simp [hv])))

end Precision

variable {A B D F : Type} [Field F]

/-- Sum over a finite enumeration. -/
def total (xs : List A) (f : A → F) : F :=
  xs.foldr (fun a z => f a + z) 0

theorem total_perm {xs ys : List A} (p : xs.Perm ys) (f : A → F) :
    total xs f = total ys f := by
  induction p with
  | nil => rfl
  | cons x _ ih =>
    change f x + _ = f x + _
    exact congrArg (f x + ·) ih
  | swap x y xs =>
    change f y + (f x + total xs f) = f x + (f y + total xs f)
    grind
  | trans _ _ h k => exact h.trans k

theorem total_map {xs : List A} (g : A → B) (f : B → F) :
    total (xs.map g) f = total xs (fun x => f (g x)) :=
  List.foldr_map

theorem total_scale (xs : List A) (u : F) (f : A → F) :
    total xs (fun x => u * f x) = u * total xs f := by
  induction xs with
  | nil => exact (Semiring.mul_zero _).symm
  | cons x xs ih =>
    change u * f x + total xs (fun y => u * f y) = u * (f x + total xs f)
    rw [ih, Semiring.left_distrib]

theorem total_zero (xs : List A) (f : A → F) (h : ∀ x ∈ xs, f x = 0) :
    total xs f = 0 := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    change f x + total xs f = 0
    rw [h x (by simp), ih (fun y hy => h y (by simp [hy])), Semiring.add_zero]

theorem total_single (xs : List A) (nd : xs.Nodup) (a : A) (mem : a ∈ xs)
    (f : A → F) (off : ∀ x, x ≠ a → f x = 0) : total xs f = f a := by
  induction xs with
  | nil => simp at mem
  | cons x xs ih =>
    obtain ⟨notin, nd'⟩ := List.nodup_cons.mp nd
    change f x + total xs f = f a
    rcases List.mem_cons.mp mem with h | h
    · subst x
      rw [total_zero xs f (fun y hy => off y (by intro eq; subst y; contradiction)),
        Semiring.add_zero]
    · have ne : x ≠ a := by intro eq; subst x; contradiction
      rw [off x ne, ih nd' h, Semiring.add_comm, Semiring.add_zero]

/-- One representative per label. -/
structure Reps (A : Type) where
  elems : List A
  nodup : elems.Nodup
  complete : ∀ a, a ∈ elems

/-- Only the left-translation laws of the finite increment group are needed. -/
structure Increments (B : Type) extends Reps B where
  add : B → B → B
  neg : B → B
  undo : ∀ t x, add (neg t) (add t x) = x
  redo : ∀ t x, add t (add (neg t) x) = x

private theorem nodup_translate (H : Increments B) (t : B) (xs : List B)
    (nd : xs.Nodup) : (xs.map (H.add t)).Nodup := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨no, nd'⟩ := List.nodup_cons.mp nd
    rw [List.map_cons, List.nodup_cons]
    refine ⟨?_, ih nd'⟩
    intro h
    obtain ⟨y, hy, eq⟩ := List.mem_map.mp h
    have same := congrArg (H.add (H.neg t)) eq
    rw [H.undo, H.undo] at same
    exact no (same ▸ hy)

theorem translation_perm (H : Increments B) (t : B) :
    (H.elems.map (H.add t)).Perm H.elems := by
  apply (List.perm_ext_iff_of_nodup (nodup_translate H t _ H.nodup) H.nodup).mpr
  intro y
  exact ⟨fun _ => H.complete y, fun _ =>
    List.mem_map.mpr ⟨H.add (H.neg t) y, H.complete _, H.redo _ _⟩⟩

/-- A nontrivial translation eigencharacter forces the full sum to vanish.
The reindexing is proved above, not assumed as an invariance of the sum. -/
theorem orthogonality (H : Increments B) (f : B → F) (t : B) (u : F)
    (ne : u ≠ 1) (eigen : ∀ x, f (H.add t x) = u * f x) :
    total H.elems f = 0 := by
  have eq : u * total H.elems f = total H.elems f := by
    rw [← total_scale, ← funext eigen, ← total_map]
    exact total_perm (translation_perm H t) f
  apply Classical.byContradiction
  intro h
  have inv := Field.mul_inv_cancel h
  have eq' := congrArg (· * (total H.elems f)⁻¹) eq
  rw [Semiring.mul_assoc, inv, Semiring.mul_one] at eq'
  exact ne eq'

/-- Shared high increments. The two factors are the inverse multiplicative
character and the additive pairing against a residue class. Only separation
of the residue classes is needed, not existence of a stationary class. -/
structure Pairing (A B F : Type) [Field F] where
  inverse : B → F
  pair : A → B → F
  nonzero : ∀ t, inverse t ≠ 0
  separates : ∀ a a', (∀ t, pair a t = pair a' t) → a = a'

variable {P : Pairing A B F} {H : Increments B}

/-- A unit class on which the quotient character of the high group is trivial. -/
def Matches (P : Pairing A B F) (a : A) : Prop :=
  ∀ t, P.inverse t * P.pair a t = 1

theorem matches_unique {a a' : A} (h : Matches P a) (h' : Matches P a') :
    a = a' := by
  apply P.separates
  intro t
  have e := congrArg (· * (P.inverse t)⁻¹) ((h t).trans (h' t).symm)
  have inv := Field.mul_inv_cancel (P.nonzero t)
  rw [CommSemiring.mul_comm (P.inverse t) (P.pair a t),
      CommSemiring.mul_comm (P.inverse t) (P.pair a' t),
      Semiring.mul_assoc, Semiring.mul_assoc, inv, Semiring.mul_one,
      Semiring.mul_one] at e
  exact e

/-- One chart for a field. The base contains the possibly unmatched factor
γ(V*)⁻¹ ψ(t⁻ᵐ V*). The next two entries are the phases of increments relative
to V*. The low weight is λ⁻¹ and is independent of the high digit. -/
structure Chart (D : Type) (P : Pairing A B F) (H : Increments B) where
  base : A → F
  inverse : A → D → B → F
  additive : A → D → B → F
  low : A → D → F
  inv_shift : ∀ a d t x, inverse a d (H.add t x) = P.inverse t * inverse a d x
  add_shift : ∀ a d t x, additive a d (H.add t x) = P.pair a t * additive a d x

namespace Chart

variable (C : Chart D P H)

/-- Integrand before including the base and the optional low weight. -/
def kernel (a : A) (d : D) (x : B) : F :=
  C.inverse a d x * C.additive a d x

/-- Sum of a complete high coset, then of a complete residue class. -/
def fiber (a : A) (d : D) : F := total H.elems (C.kernel a d)

def block (ds : Reps D) (weight : A → D → F) (a : A) : F :=
  total ds.elems (fun d => weight a d * C.fiber a d)

/-- A full finite Tate sum in coset coordinates. -/
def tate (as : Reps A) (ds : Reps D) (weight : A → D → F) : F :=
  total as.elems (fun a =>
    total ds.elems (fun d =>
      total H.elems (fun x => weight a d * (C.base a * C.kernel a d x))))

def numerator (as : Reps A) (ds : Reps D) : F := C.tate as ds C.low

def denominator (as : Reps A) (ds : Reps D) : F :=
  C.tate as ds (fun _ _ => 1)

theorem tate_blocks (as : Reps A) (ds : Reps D) (weight : A → D → F) :
    C.tate as ds weight =
      total as.elems (fun a => C.base a * C.block ds weight a) := by
  unfold tate block fiber
  apply congrArg (total as.elems)
  funext a
  rw [← total_scale]
  apply congrArg (total ds.elems)
  funext d
  rw [total_scale, total_scale, ← Semiring.mul_assoc,
    CommSemiring.mul_comm (weight a d) (C.base a), Semiring.mul_assoc]

theorem off_fiber (a : A) (d : D) (no : ¬ Matches P a) : C.fiber a d = 0 := by
  unfold Matches at no
  obtain ⟨t, bad⟩ := Classical.not_forall.mp no
  apply orthogonality H (C.kernel a d) t _ bad
  intro x
  unfold kernel
  rw [C.inv_shift, C.add_shift]
  grind

theorem off_block (ds : Reps D) (weight : A → D → F)
    (a : A) (no : ¬ Matches P a) : C.block ds weight a = 0 := by
  apply total_zero
  intro d _
  rw [C.off_fiber a d no, Semiring.mul_zero]

/-- No selected residue class implies every such Tate sum vanishes. -/
theorem no_match (as : Reps A) (ds : Reps D) (weight : A → D → F)
    (no : ¬ ∃ a, Matches P a) : C.tate as ds weight = 0 := by
  rw [C.tate_blocks]
  apply total_zero
  intro a _
  rw [C.off_block ds weight a (fun h => no ⟨a,h⟩), Semiring.mul_zero]

/-- Every nonzero denominator forces a unique surviving residue class. -/
theorem selected (as : Reps A) (ds : Reps D) (nz : C.denominator as ds ≠ 0) :
    ∃ a, Matches P a ∧ ∀ a', Matches P a' → a' = a := by
  have ex : ∃ a, Matches P a := by
    apply Classical.byContradiction
    exact fun no => nz (C.no_match as ds _ no)
  obtain ⟨a, ha⟩ := ex
  exact ⟨a, ha, fun _ h => matches_unique h ha⟩

theorem stationary (as : Reps A) (ds : Reps D) (weight : A → D → F)
    {a : A} (ha : Matches P a) :
    C.tate as ds weight = C.base a * C.block ds weight a := by
  rw [C.tate_blocks]
  apply total_single _ as.nodup a (as.complete a)
  intro y hy
  rw [C.off_block ds weight y (fun h => hy (matches_unique h ha)), Semiring.mul_zero]

/-- When r = b the low weight is constant on the selected class. -/
theorem constant_low (as : Reps A) (ds : Reps D) {a : A} (ha : Matches P a)
    {k : F} (hk : ∀ d, C.low a d = k) :
    C.numerator as ds = k * C.denominator as ds := by
  unfold numerator denominator
  rw [C.stationary as ds _ ha, C.stationary as ds _ ha]
  unfold block
  simp only [hk, Semiring.one_mul]
  rw [total_scale, ← Semiring.mul_assoc,
    CommSemiring.mul_comm (C.base a) k, Semiring.mul_assoc]

end Chart

/-- On the surviving class implement (6) and the comparison of λ, without
assuming equality of either base, either full integrand, or either sum. -/
structure MatchedIncrements (C C' : Chart D P H) (a : A) : Prop where
  inverse : ∀ d x, C.inverse a d x = C'.inverse a d x
  additive : ∀ d x, C.additive a d x = C'.additive a d x
  low : ∀ d, C.low a d = C'.low a d

variable (as : Reps A) (ds : Reps D) (C C' : Chart D P H)

/-- In the r = j < b case the common base need not transfer. It occurs
once on each side after multiplying out the two ratios. -/
theorem matched_cross {a : A} (ha : Matches P a) (h : MatchedIncrements C C' a) :
    C.numerator as ds * C'.denominator as ds =
      C'.numerator as ds * C.denominator as ds := by
  unfold Chart.numerator Chart.denominator
  rw [C.stationary as ds _ ha, C'.stationary as ds _ ha,
      C'.stationary as ds _ ha, C.stationary as ds _ ha]
  have fibers : ∀ d, C.fiber a d = C'.fiber a d := by
    intro d
    unfold Chart.fiber Chart.kernel
    simp only [h.inverse, h.additive]
  unfold Chart.block
  simp only [h.low, fibers]
  grind

/-- Finite cross-ratio theorem. The depth split controls which comparison
data the proof uses. In particular no nonvanishing assumption is needed. -/
theorem tate_cross (b j : Nat)
    (shallow : b ≤ j → ∀ a, Matches P a →
      ∃ k, (∀ d, C.low a d = k) ∧ (∀ d, C'.low a d = k))
    (deep : j < b → ∀ a, Matches P a → MatchedIncrements C C' a) :
    C.numerator as ds * C'.denominator as ds =
      C'.numerator as ds * C.denominator as ds := by
  by_cases ex : ∃ a, Matches P a
  · obtain ⟨a, ha⟩ := ex
    by_cases le : b ≤ j
    · obtain ⟨k, h, h'⟩ := shallow le a ha
      rw [C.constant_low as ds ha h, C'.constant_low as ds ha h']
      rw [Semiring.mul_assoc, Semiring.mul_assoc, CommSemiring.mul_comm
        (C.denominator as ds) (C'.denominator as ds)]
    · exact matched_cross as ds C C' ha (deep (by omega) a ha)
  · unfold Chart.numerator
    rw [C.no_match as ds _ ex, C'.no_match as ds _ ex,
      Semiring.zero_mul, Semiring.zero_mul]

private theorem div_of_cross {u v u' v' : F} (nv : v ≠ 0) (nv' : v' ≠ 0)
    (cross : u * v' = u' * v) : u / v = u' / v' := by
  calc
    u / v = (u * v') * (v⁻¹ * v'⁻¹) := by
      rw [Field.div_eq_mul_inv]
      have inv := Field.mul_inv_cancel nv'
      grind
    _ = (u' * v) * (v⁻¹ * v'⁻¹) := by rw [cross]
    _ = u' / v' := by
      rw [Field.div_eq_mul_inv]
      have inv := Field.mul_inv_cancel nv
      grind

/-- With the usual nonvanishing input the normalized Tate ratios agree.
The common factor outside is the matched exterior value λ(t^m).
Any common normalization within each field has already been removed. -/
theorem tate_ratio (b j : Nat) (outside : F)
    (shallow : b ≤ j → ∀ a, Matches P a →
      ∃ k, (∀ d, C.low a d = k) ∧ (∀ d, C'.low a d = k))
    (deep : j < b → ∀ a, Matches P a → MatchedIncrements C C' a)
    (nz : C.denominator as ds ≠ 0) (nz' : C'.denominator as ds ≠ 0) :
    outside * (C.numerator as ds / C.denominator as ds) =
      outside * (C'.numerator as ds / C'.denominator as ds) := by
  exact congrArg (outside * ·)
    (div_of_cross nz nz' (tate_cross as ds C C' b j shallow deep))

end BinaryLL.Twists

