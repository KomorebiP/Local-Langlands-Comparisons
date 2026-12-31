import Contact

/-!
Determinant interpolation and comparison with a preassigned family.
The analytic inputs, type classification and local converse theorem are
supplied by the caller.
-/
namespace LocalMultiplicity
open LocalContact

section FactorProofs
variable {C D : Type} [Factors C]

/-- After dividing out the common tame pair, a factor has one base
and changes in the two determinant arguments. -/
structure Profile (D C : Type) where
  base : C
  left : D → C
  right : D → C

def Profile.value (P : Profile D C) (a b : Nat) (x y : D) : C :=
  power P.base (a*b) * (power (P.left x) b * power (P.right y) a)

theorem interpolation (P : Profile D C) (a b : Nat) (x y : D) :
    P.value a b x y * power P.base (b+a) =
      power P.base (a*b) * power (P.base * P.left x) b *
      power (P.base * P.right y) a := by
  unfold Profile.value
  rw [power_add, power_distrib, power_distrib]
  ac_rfl

theorem anchor_extension {P Q : Profile D C}
    (base : P.base = Q.base)
    (first : ∀ x, P.base * P.left x = Q.base * Q.left x)
    (second : ∀ y, P.base * P.right y = Q.base * Q.right y)
    (a b : Nat) (x y : D) :
    P.value a b x y = Q.value a b x y := by
  apply Factors.cancel (z := power P.base (b+a))
  rw [interpolation, first x, second y, base, interpolation]

theorem matched_product {P Q : Profile D C} {a b : Nat} {x y : D} {g h : C}
    (base : P.base = Q.base)
    (first : ∀ t, P.base * P.left t = Q.base * Q.left t)
    (second : ∀ t, P.base * P.right t = Q.base * Q.right t)
    (depthZero : g = h) :
    g * P.value a b x y = h * Q.value a b x y := by
  rw [depthZero, anchor_extension base first second]

def replacement (m : Nat) (plain changed : C) : C :=
  power plain (m-1) * changed

theorem disjoint {m : Nat} {p q x y g h : C}
    (arith : g = replacement m p x) (split : h = replacement m q y)
    (plain : p = q) (changed : x = y) : g = h := by
  rw [arith, split, plain, changed]

end FactorProofs

/-- Either the complete table through three applies or the row is
within the test range of the external partner. -/
theorem room {r t : Nat} (small : r ≤ 2) :
    (r ≤ 3 ∧ t ≤ 3) ∨ 2*r ≤ t := by omega

/-- A is an arithmetic row and B its possible matrix label. Only the
indicated ranges and subsets of the functions are used. -/
structure Data (A B C : Type) where
  rank : A → Nat
  pos : ∀ x, 0 < rank x
  arith : A → A → C
  matrix : B → B → C
  inside : A → Prop
  classOf : B → Prop
  old : A → B
  newRow : A → B
  cut : Nat
  same : ∀ x y, inside x → inside y →
    arith x y = matrix (newRow x) (newRow y)
  cover : ∀ y, rank y ≤ cut → classOf (old y) →
    ∃ z, inside z ∧ rank z = rank y ∧ newRow z = old y
  injective : ∀ z y, rank y ≤ cut → rank z = rank y → old z = old y → z = y
  converse : ∀ x, inside x → rank x ≤ cut →
    (∀ y, 2 * rank y ≤ rank x → arith x y = matrix (newRow x) (old y)) →
    newRow x = old x
  outside : ∀ x y, inside x → rank y ≤ cut → ¬inside y → ¬classOf (old y) →
    arith x y = matrix (newRow x) (old y)

variable {A B C : Type}

theorem separate (S : Data A B C) {y : A} (bound : S.rank y ≤ S.cut)
    (known : ∀ z, S.rank z = S.rank y → S.inside z → S.newRow z = S.old z)
    (out : ¬S.inside y) : ¬S.classOf (S.old y) := by
  intro bad
  obtain ⟨z, hz, eq, image⟩ := S.cover y bound bad
  rw [known z eq hz] at image
  exact out ((S.injective z y bound eq image) ▸ hz)

theorem test (S : Data A B C) {x y : A} (hx : S.inside x)
    (bound : S.rank y ≤ S.cut)
    (known : ∀ z, S.rank z = S.rank y → S.inside z → S.newRow z = S.old z) :
    S.arith x y = S.matrix (S.newRow x) (S.old y) := by
  by_cases h : S.inside y
  · rw [S.same x y hx h, known y rfl h]
  · exact S.outside x y hx bound h (separate S bound known h)

theorem coherence (S : Data A B C) (m : Nat) :
    ∀ x, S.rank x = m → m ≤ S.cut → S.inside x → S.newRow x = S.old x := by
  induction m using Nat.strongRecOn with
  | ind m ih =>
    intro x rank bound hx
    apply S.converse x hx (by omega)
    intro y half
    have py := S.pos y
    exact test S hx (by omega) (fun z eq => ih (S.rank y) (by omega) z eq (by omega))

theorem through_cut (S : Data A B C) {x y : A}
    (hx : S.inside x) (hy : S.rank y ≤ S.cut) :
    S.arith x y = S.matrix (S.newRow x) (S.old y) :=
  test S hx hy (fun z eq => coherence S (S.rank y) z eq hy)

#print axioms interpolation
#print axioms anchor_extension
#print axioms matched_product
#print axioms disjoint
#print axioms room
#print axioms separate
#print axioms test
#print axioms coherence
#print axioms through_cut

end LocalMultiplicity
