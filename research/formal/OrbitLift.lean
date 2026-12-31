import Std

/-!
Section 19. The two row spaces can be infinite, as can the set of
unramified twists. The finite data are labels for their orbits. A label
is required to be attained and its fibers must be exactly twist orbits.
No representatives or matching between the label sets are supplied.
-/
namespace LocalOrbitLift

universe u v w

section Finite

variable {m n : Nat}

/-- Delete one value from a finite target, retaining its original order. -/
def omitValue (a i : Fin (n + 1)) (hi : i ≠ a) : Fin n :=
  ⟨if i.val < a.val then i.val else i.val - 1, by split <;> omega⟩

theorem omitValue_injective (a i j : Fin (n + 1)) (hi : i ≠ a) (hj : j ≠ a)
    (h : omitValue a i hi = omitValue a j hj) : i = j := by
  have hv := congrArg Fin.val h
  simp only [omitValue] at hv
  split at hv <;> split at hv <;> omega

/-- Remove the image of the last source value and apply induction. -/
theorem finite_bound (f : Fin m → Fin n) (hf : Function.Injective f) : m ≤ n := by
  induction n generalizing m with
  | zero =>
    cases m with
    | zero => exact Nat.le_refl _
    | succ m => exact Fin.elim0 (f 0)
  | succ n ih =>
    cases m with
    | zero => exact Nat.zero_le _
    | succ m =>
      have hne (i : Fin m) : f i.castSucc ≠ f (Fin.last m) := by
        intro h
        have hi : i.val = m := congrArg Fin.val (hf h)
        omega
      let g : Fin m → Fin n :=
        fun i => omitValue (f (Fin.last m)) (f i.castSucc) (hne i)
      have hg : Function.Injective g := by
        intro i j h
        have he := hf (omitValue_injective _ _ _ (hne i) (hne j) h)
        exact Fin.ext (congrArg (@Fin.val (m + 1)) he)
      exact Nat.succ_le_succ (ih g hg)

/-- Omitting any target value would contradict the finite bound. -/
theorem finite_onto (f : Fin m → Fin n) (hf : Function.Injective f)
    (count : n ≤ m) : Function.Surjective f := by
  cases n with
  | zero => exact fun y => Fin.elim0 y
  | succ n =>
    intro y
    by_cases h : ∃ i, f i = y
    · exact h
    · have hne (i : Fin m) : f i ≠ y := fun e => h ⟨i, e⟩
      let g : Fin m → Fin n := fun i => omitValue y (f i) (hne i)
      have hg : Function.Injective g := by
        intro i j e
        exact hf (omitValue_injective y _ _ (hne i) (hne j) e)
      have hle := finite_bound g hg
      omega

/-- Representatives can be chosen by induction on the number of labels. -/
theorem finite_selection {A : Type u} (P : Fin n → A → Prop)
    (h : ∀ i, ∃ a, P i a) : ∃ s : Fin n → A, ∀ i, P i (s i) := by
  induction n with
  | zero => exact ⟨Fin.elim0, fun i => Fin.elim0 i⟩
  | succ n ih =>
    obtain ⟨a, ha⟩ := h 0
    obtain ⟨s, hs⟩ := ih (fun i => P i.succ) (fun i => h i.succ)
    refine ⟨Fin.cases (motive := fun _ => A) a s, ?_⟩
    intro i
    induction i using Fin.cases with
    | zero => simpa only [Fin.cases_zero] using ha
    | succ j => simpa only [Fin.cases_succ] using hs j

end Finite

variable {G : Type u} {X : Type v} {Y : Type w}
variable {m n : Nat} {twX : G → X → X} {twY : G → Y → Y}

/-- An enumeration of the orbits, without an enumeration of their members. -/
structure Labels (tw : G → X → X) (size : Nat) where
  index : X → Fin size
  attained : Function.Surjective index
  same : ∀ x y, index x = index y ↔ ∃ g, tw g x = y

def Equivariant (a : G → X → X) (b : G → Y → Y) (f : X → Y) : Prop :=
  ∀ g x, f (a g x) = b g (f x)

variable (src : Labels twX m) (tgt : Labels twY n) (f : X → Y)

/-- A twist of an image has a preimage in the original orbit. -/
theorem fills_orbit (eqv : Equivariant twX twY f) (x : X) (y : Y) :
    tgt.index (f x) = tgt.index y ↔ ∃ g, f (twX g x) = y := by
  rw [tgt.same]
  constructor
  · rintro ⟨g, hg⟩
    exact ⟨g, (eqv g x).trans hg⟩
  · rintro ⟨g, hg⟩
    exact ⟨g, (eqv g x).symm.trans hg⟩

theorem stabilizer_iff (eqv : Equivariant twX twY f) (inj : Function.Injective f)
    (g : G) (x : X) : twY g (f x) = f x ↔ twX g x = x := by
  rw [← eqv g x]
  exact ⟨fun h => inj h, congrArg f⟩

theorem reflects_orbits (eqv : Equivariant twX twY f) (inj : Function.Injective f)
    (x y : X) : tgt.index (f x) = tgt.index (f y) ↔ src.index x = src.index y := by
  rw [fills_orbit tgt f eqv, src.same]
  constructor
  · rintro ⟨g, hg⟩
    exact ⟨g, inj hg⟩
  · rintro ⟨g, hg⟩
    exact ⟨g, congrArg f hg⟩

/-- Build the induced map and prove that it works for every representative. -/
theorem induced_map (eqv : Equivariant twX twY f) :
    ∃ p : Fin m → Fin n, ∀ x, p (src.index x) = tgt.index (f x) := by
  obtain ⟨s, hs⟩ := finite_selection (fun i x => src.index x = i) src.attained
  refine ⟨fun i => tgt.index (f (s i)), ?_⟩
  intro x
  obtain ⟨g, hg⟩ := (src.same _ _).mp (hs (src.index x))
  exact (fills_orbit tgt f eqv _ _).mpr ⟨g, congrArg f hg⟩

theorem induced_injective (eqv : Equivariant twX twY f) (inj : Function.Injective f)
    (p : Fin m → Fin n) (hp : ∀ x, p (src.index x) = tgt.index (f x)) :
    Function.Injective p := by
  intro i j hij
  obtain ⟨x, rfl⟩ := src.attained i
  obtain ⟨y, rfl⟩ := src.attained j
  rw [hp, hp] at hij
  exact (reflects_orbits src tgt f eqv inj x y).mp hij

theorem orbit_bijection (eqv : Equivariant twX twY f) (inj : Function.Injective f)
    (count : n ≤ m) :
    ∃ p : Fin m → Fin n, (∀ x, p (src.index x) = tgt.index (f x)) ∧
      Function.Injective p ∧ Function.Surjective p := by
  obtain ⟨p, hp⟩ := induced_map src tgt f eqv
  have hi := induced_injective src tgt f eqv inj p hp
  exact ⟨p, hp, hi, finite_onto p hi count⟩

/-- An arbitrary target row is a twist of an image in its orbit. -/
theorem lift_surjectivity (eqv : Equivariant twX twY f)
    (p : Fin m → Fin n) (hp : ∀ x, p (src.index x) = tgt.index (f x))
    (onto : Function.Surjective p) : Function.Surjective f := by
  intro y
  obtain ⟨i, hi⟩ := onto (tgt.index y)
  obtain ⟨x, rfl⟩ := src.attained i
  obtain ⟨g, hg⟩ := (fills_orbit tgt f eqv x y).mp ((hp x).symm.trans hi)
  exact ⟨twX g x, hg⟩

include src tgt in
theorem equivariant_bijection (eqv : Equivariant twX twY f) (inj : Function.Injective f)
    (count : m = n) : Function.Injective f ∧ Function.Surjective f := by
  obtain ⟨p, hp, _, onto⟩ := orbit_bijection src tgt f eqv inj (Nat.le_of_eq count.symm)
  exact ⟨inj, lift_surjectivity src tgt f eqv p hp onto⟩

/- The counts from the two tables of Section 19. Their interpretation
   as numbers of orbits enters through the two Labels inputs below. -/
def byDigit : Nat :=
  (60 + 9 + (90 + 18 + 27) + 144) + 3 * (120 + 225) + 30 * 255 +
  (30 + 1 + 5 + 4 + 73 + 16 + 98 + 64)

def bySelfTwist : Nat :=
  (128 - 8) + (9 * (64 - 4) - 6) / 2 + (225 * (16 - 1) - 9 * (4 - 1)) / 4 +
  (255^2 - 15^2) / 8

theorem rank_eight_counts : byDigit = 9324 ∧ bySelfTwist = 9324 := by decide

theorem rank_eight_bijection (arithmetic : Labels twX byDigit)
    (splitSide : Labels twY bySelfTwist) (eqv : Equivariant twX twY f)
    (inj : Function.Injective f) : Function.Injective f ∧ Function.Surjective f :=
  equivariant_bijection arithmetic splitSide f eqv inj
    (rank_eight_counts.1.trans rank_eight_counts.2.symm)

#print axioms omitValue_injective
#print axioms finite_bound
#print axioms finite_onto
#print axioms finite_selection
#print axioms fills_orbit
#print axioms stabilizer_iff
#print axioms reflects_orbits
#print axioms induced_map
#print axioms induced_injective
#print axioms orbit_bijection
#print axioms lift_surjectivity
#print axioms equivariant_bijection
#print axioms rank_eight_counts
#print axioms rank_eight_bijection
end LocalOrbitLift
