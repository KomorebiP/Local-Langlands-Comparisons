import BinaryLL.Direct

/-!
Arithmetic consequences of restriction and the gluing argument.
The local field and representation theory, the existence of the
initial matching, and the action laws are external.
-/
set_option autoImplicit false
namespace BinaryLL.Closure
open BinaryLL.BoundedRule

set_option maxRecDepth 4096
set_option maxHeartbeats 3000000

def familyCount (u : Nat) := exact 2 8 8 u
def centeredCount (u : Nat) := (8/u) * familyCount u

theorem swanEight :
    [1,2,4,8].map familyCount = [120,267,837,8100] ∧
    ([1,2,4,8].map familyCount).sum = 9324 ∧
    [1,2,4,8].map centeredCount = [960,1068,1674,8100] ∧
    ([1,2,4,8].map centeredCount).sum = 11802 := by decide +kernel

/-- After denominators are cleared in the finite step-function integral,
each reciprocal-order comparison contributes an inequality. -/
theorem step_comparison {I : Type} (l : List I) (x y : I → Nat)
    (point : ∀ i, x i ≤ y i) : (l.map x).sum ≤ (l.map y).sum := by
  induction l with
  | nil => exact Nat.le_refl 0
  | cons i l ih =>
    simp only [List.map_cons, List.sum_cons]
    exact Nat.add_le_add (point i) ih

/-- h = e(T/E), a = e(T/M); the first precision is the different
bound, the second is the automorphism bound. -/
theorem two_precisions (a d diff b l top : Nat)
    (pos : 0 < a) (last : l < b)
    (seg : diff + 1 + b = 2*d) (act : a*b ≤ top) :
    2*(a*d) = a*diff + a*(1+b) ∧
    a*(1+l) < min (a+top) (a*(1+b)) := by
  have eq := congrArg (fun j => a*j) seg
  simp only [Nat.mul_add, Nat.mul_one, Nat.mul_left_comm a 2] at eq
  have lt := Nat.mul_lt_mul_of_pos_left last pos
  simp only [Nat.mul_add, Nat.mul_one]
  omega

/-- The strict contact bound singles out a unique root. Here dist
denotes a contact valuation, scaled to integral values on a finite
set and capped at a finite value above the cutoff. -/
theorem unique_near {T : Type} (dist : T → T → Nat) (z : T)
    (ultra : ∀ x y, min (dist z x) (dist z y) ≤ dist x y)
    (roots : T → Prop) (cut : Nat)
    (bound : ∀ x y, roots x → roots y → x ≠ y → dist x y ≤ cut)
    (x y : T) (hx : roots x) (hy : roots y)
    (cx : cut < dist z x) (cy : cut < dist z y) : x = y := by
  apply Classical.byContradiction
  intro h
  have b := bound x y hx hy h
  have u := ultra x y
  omega

/-- An equality of induced orbits is enough. No choice of ordering of
the two inducing constituents is needed. -/
theorem orbit_injective {U V X Y : Type} (c : U → V)
    (ind : U → X) (lift : V → Y) (s : U → U) (t : V → V)
    (inj : ∀ x y, c x = c y → x = y)
    (equiv : ∀ x, c (s x) = t (c x))
    (orbit : ∀ x y, lift x = lift y → x = y ∨ x = t y)
    (const : ∀ x, ind (s x) = ind x) (x y : U)
    (equal : lift (c x) = lift (c y)) : ind x = ind y := by
  rcases orbit _ _ equal with h|h
  · rw [inj _ _ h]
  · rw [← equiv] at h
    rw [inj _ _ h, const]

/-- Twist extension of a partial matching. A conductor detector on
matched pairs reflects membership of the initial domain. -/
theorem extend_injective {X P C : Type}
    (tw : C → X → X) (act : C → P → P)
    (m : X → P → Prop) (domain : X → Prop) (target : P → Prop)
    (move : ∀ c x p, m x p → m (tw c x) (act c p))
    (detect : ∀ x p, m x p → (domain x ↔ target p))
    (faithful : ∀ x y p, domain x → domain y → m x p → m y p → x = y)
    (cancel : ∀ c x y, tw c x = tw c y → x = y)
    (x y : X) (p : P) (mx : m x p) (my : m y p)
    (covered : ∃ c, domain (tw c x)) : x = y := by
  obtain ⟨c,h⟩ := covered
  have a := move c x p mx
  have b := move c y p my
  have h' := (detect _ _ b).mpr ((detect _ _ a).mp h)
  exact cancel c _ _ (faithful _ _ _ h h' a b)

theorem extend_onto {X P C : Type}
    (tw : C → X → X) (act : C → P → P)
    (m : X → P → Prop) (target : P → Prop) (inv : C → C)
    (move : ∀ c x p, m x p → m (tw c x) (act c p))
    (undo : ∀ c p, act (inv c) (act c p) = p)
    (onto : ∀ p, target p → ∃ x, m x p)
    (p : P) (covered : ∃ c, target (act c p)) : ∃ x, m x p := by
  obtain ⟨c,h⟩ := covered
  obtain ⟨x,a⟩ := onto _ h
  have b := move (inv c) x _ a
  rw [undo] at b
  exact ⟨_,b⟩

end BinaryLL.Closure
