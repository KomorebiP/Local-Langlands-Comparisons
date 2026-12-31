import Std

/-!
# Finite parts of the transfer argument

I clear a common positive denominator in the Gauss weights and the root
contacts. The identity embedding contributes the radius itself. All other
contacts are finite. The numerical hypotheses below are the coefficient
divisibility dichotomy, agreement on the low terms, the contact formula,
the ultrametric inequalities, the distance to the other roots and the
conductor identities from the manuscript. I prove agreement at the closed
cut, uniqueness at the contact threshold and the split of the Tate sums.

The last part uses arbitrary coefficient operations subject to explicit
algebraic laws. It proves cancellation and equality by cross multiplication
given the permutations, translation laws and matched data on survivors.
I do not construct local fields, prove the Herbrand or stationary phase
formulas, realize the matched triples, or prove nonvanishing of Tate sums.
-/

namespace Komorebi.Transfer

/-! ## Gauss minima for the two coefficient lists -/

/-- A nonzero candidate from the coefficient of Z^j in the i-th summand.
    The extra valuation comes from the binomial coefficient. -/
structure Term where
  i : Nat
  j : Nat
  extra : Nat

def weight (d r : Nat) (t : Term) : Nat := (t.i + t.extra) * d + t.j * r

def Admissible (e : Nat) (t : Term) : Prop :=
  e ≤ t.i ∧ 0 < t.j ∧ (t.extra = 0 ∨ e ≤ t.extra)

def Visible (e : Nat) (t : Term) : Prop := t.i < 2 * e ∧ t.extra = 0

theorem visible_of_weight {e d r : Nat} (_hd : 0 < d) (hr : 0 < r)
    {t : Term} (ht : Admissible e t) (h : weight d r t ≤ 2 * e * d) :
    Visible e t := by
  obtain ⟨hi, hj, hval⟩ := ht
  have hp := Nat.mul_pos hj hr
  unfold weight at h
  have hs : t.i + t.extra < 2 * e := by
    exact Nat.lt_of_mul_lt_mul_right (a := d) (by omega)
  unfold Visible
  omega

/-- At fixed Z-degree there is only one candidate of a given low weight.
    This supplies the strict minimum needed before taking the coefficient sum. -/
theorem unique_low_term {e d r : Nat} (hd : 0 < d) (hr : 0 < r)
    {s t : Term} (hs : Admissible e s) (ht : Admissible e t) (hj : s.j = t.j)
    (hw : weight d r s = weight d r t) (h : weight d r s ≤ 2 * e * d) :
    s = t := by
  have h₁ := (visible_of_weight hd hr hs h).2
  have h₂ := (visible_of_weight hd hr ht (hw ▸ h)).2
  unfold weight at hw
  rw [h₁, h₂, Nat.add_zero, Nat.add_zero, hj] at hw
  have hi := Nat.eq_of_mul_eq_mul_right hd (Nat.add_right_cancel hw)
  cases s
  cases t
  simp_all only

def IsMinimum (xs : List Term) (d r m : Nat) : Prop :=
  (∃ t ∈ xs, weight d r t = m) ∧ ∀ t ∈ xs, m ≤ weight d r t

structure Matched (e : Nat) (xs ys : List Term) : Prop where
  left : ∀ t ∈ xs, Admissible e t
  right : ∀ t ∈ ys, Admissible e t
  low : ∀ t, Visible e t → (t ∈ xs ↔ t ∈ ys)

theorem gauss_minimum {e d r m n : Nat} (hd : 0 < d) (hr : 0 < r)
    {xs ys : List Term} (hm : Matched e xs ys)
    (hx : IsMinimum xs d r m) (hy : IsMinimum ys d r n)
    (cut : m ≤ 2 * e * d ∨ n ≤ 2 * e * d) : m = n := by
  obtain ⟨⟨s, hs, hsm⟩, hxmin⟩ := hx
  obtain ⟨⟨t, ht, htn⟩, hymin⟩ := hy
  have hmn : m ≤ 2 * e * d → n ≤ m := by
    intro hm'
    have hv := visible_of_weight hd hr (hm.left s hs) (hsm ▸ hm' : weight d r s ≤ _)
    exact Nat.le_trans (hymin s ((hm.low s hv).mp hs)) (Nat.le_of_eq hsm)
  have hnm : n ≤ 2 * e * d → m ≤ n := by
    intro hn'
    have hv := visible_of_weight hd hr (hm.right t ht) (htn ▸ hn' : weight d r t ≤ _)
    exact Nat.le_trans (hxmin t ((hm.low t hv).mpr ht)) (Nat.le_of_eq htn)
  omega

/-! ## Contacts after clearing denominators -/

def profile (contacts : List Nat) (r : Nat) : Nat :=
  r + (contacts.map (fun c => min r c)).sum

theorem profile_strict (contacts : List Nat) {r s : Nat} (h : r < s) :
    profile contacts r < profile contacts s := by
  unfold profile
  induction contacts with
  | nil => simpa using h
  | cons c cs ih =>
    simp only [List.map_cons, List.sum_cons]
    omega

/-- At a common positive denominator d, the two radii reaching 2ed coincide.
    The second field only needs its Gauss model at the first radius. -/
theorem equal_threshold {e d r s : Nat} (hd : 0 < d) (hr : 0 < r)
    {xs ys : List Term} (hm : Matched e xs ys) (cs ct : List Nat)
    (hx : IsMinimum xs d r (e * d + profile cs r))
    (hy : IsMinimum ys d r (e * d + profile ct r))
    (hs : profile cs r = e * d) (ht : profile ct s = e * d) : r = s := by
  have cut : e * d + profile cs r ≤ 2 * e * d := by
    rw [Nat.mul_assoc]
    omega
  have heq := gauss_minimum hd hr hm hx hy (.inl cut)
  rcases Nat.lt_trichotomy r s with h | h | h
  · have := profile_strict ct h
    omega
  · exact h
  · have := profile_strict ct h
    omega

/-- With a closest root chosen, the two ultrametric inequalities give the
    exact minimum even when the two distances in the minimum coincide. -/
theorem closest_min {x y z : Nat} (closest : y ≤ x)
    (ultra₁ : min x y ≤ z) (ultra₂ : min x z ≤ y) : y = min x z := by
  omega

/-- Distances and contacts here have the common baseline valuation of the
    prime removed. The lower bound on the sum comes from the approximate
    polynomial equation. The last strict bound is the allowed-extension cut. -/
theorem unique_close_root {A : Type} (root : A) (others : List A)
    (distance contact : A → Nat) (b target : Nat)
    (closest : ∀ y ∈ others, distance y ≤ distance root)
    (ultra : ∀ y ∈ others, min (distance root) (distance y) ≤ contact y ∧
                          min (distance root) (contact y) ≤ distance y)
    (separated : ∀ y ∈ others, contact y < b)
    (approximation : target ≤ distance root + (others.map distance).sum)
    (threshold : profile (others.map contact) b = target) :
    b ≤ distance root ∧ ∀ y ∈ others, distance y < b := by
  have eq : ∀ y ∈ others, distance y = min (distance root) (contact y) := by
    intro y hy
    exact closest_min (closest y hy) (ultra y hy).1 (ultra y hy).2
  have hp : target ≤ profile (others.map contact) (distance root) := by
    unfold profile
    rw [List.map_map, ← List.map_congr_left
      (g := (fun c => min (distance root) c) ∘ contact) eq]
    exact approximation
  constructor
  · apply Nat.le_of_not_gt
    intro h
    have := profile_strict (others.map contact) h
    omega
  · intro y hy
    rw [eq y hy]
    exact Nat.lt_of_le_of_lt (Nat.min_le_right _ _) (separated y hy)

/-! ## Conductor arithmetic for a deep twisting character -/

/-- b is the transferred precision, c the inducing break, i the first
    matched shift. L is the averaging depth and r the retained precision. -/
structure TateCut (j a m δ b c i L r : Nat) : Prop where
  conductor : c + 1 + δ = j * m + j
  traceDigit : b + 1 + δ = j * (a + 1)
  primeWindow : j * (m - a) + b + 1 = c + 1
  first : i + b = c + 1
  positive : 1 ≤ r
  pairing : L + r = c + 1
  linear : c + 1 ≤ 2 * L
  annihilates : b ≤ L
  matched : i ≤ L
  retained : r ≤ b
  casesOf : (r = b ∧ L = i) ∨ (r = i ∧ i < b ∧ L = b)

theorem tate_cut {j a m δ b c i : Nat}
    (ha : 1 ≤ a) (hab : a ≤ b) (ham : a ≤ m)
    (hb : b + δ + 1 = j * (a + 1)) (hc : c = b + j * (m - a))
    (hi : i = j * (m - a) + 1) :
    TateCut j a m δ b c i (max i b) (min i b) := by
  have hm : j * (m - a) + j * a = j * m := by
    rw [← Nat.mul_add, Nat.sub_add_cancel ham]
  have hj : j * (a + 1) = j * a + j := Nat.mul_succ j a
  constructor <;> omega

#print axioms visible_of_weight
#print axioms unique_low_term
#print axioms gauss_minimum
#print axioms profile_strict
#print axioms equal_threshold
#print axioms closest_min
#print axioms unique_close_root
#print axioms tate_cut

/-! ## Finite cancellation

The low character below includes the inverse in the Tate sum. The raw
weight includes both the deep character and the additive kernel. The
coefficient laws are valid over any commutative field. They are arguments
to the lemmas, so no particular construction of complex numbers is needed.
-/

class Coeff (C : Type) extends Zero C, One C, Add C, Mul C where
  zeroAdd : ∀ x : C, 0 + x = x
  addZero : ∀ x : C, x + 0 = x
  addAssoc : ∀ x y z : C, (x + y) + z = x + (y + z)
  addComm : ∀ x y : C, x + y = y + x
  oneMul : ∀ x : C, 1 * x = x
  mulZero : ∀ x : C, x * 0 = 0
  mulAssoc : ∀ x y z : C, (x * y) * z = x * (y * z)
  mulComm : ∀ x y : C, x * y = y * x
  distrib : ∀ x y z : C, x * (y + z) = x * y + x * z
  cancel : ∀ x y z : C, z ≠ 0 → x * z = y * z → x = y

section
variable {A B Z C : Type} [Coeff C]

private theorem exchange (x y z : C) : x * (y * z) = y * (x * z) := by
  rw [← Coeff.mulAssoc, Coeff.mulComm x y, Coeff.mulAssoc]

def total (f : A → C) : List A → C
  | [] => 0
  | x :: xs => f x + total f xs

theorem total_perm (f : A → C) {xs ys : List A} (p : xs.Perm ys) :
    total f xs = total f ys := by
  induction p with
  | nil => rfl
  | cons x _ ih => simp only [total, ih]
  | swap x y xs =>
    simp only [total]
    rw [← Coeff.addAssoc, Coeff.addComm (f y) (f x), Coeff.addAssoc]
  | trans _ _ ih ik => exact ih.trans ik

theorem total_append (f : A → C) (xs ys : List A) :
    total f (xs ++ ys) = total f xs + total f ys := by
  induction xs with
  | nil => exact (Coeff.zeroAdd _).symm
  | cons x xs ih => simp only [List.cons_append, total, ih, Coeff.addAssoc]

theorem total_scaled (f : A → C) (g : Z → C) (u : Z → A) (k : C)
    (xs : List Z) (hyp : ∀ z ∈ xs, f (u z) = k * g z) :
    total f (xs.map u) = k * total g xs := by
  induction xs with
  | nil => exact (Coeff.mulZero _).symm
  | cons z zs ih =>
    obtain ⟨hz, ht⟩ := List.forall_mem_cons.mp hyp
    simp only [List.map_cons, total, hz, ih ht, Coeff.distrib]

/-- Translation by a single element with nontrivial multiplier suffices. -/
theorem orbit_zero {f : A → C} {xs : List A} (u : A → A) (k : C)
    (p : (xs.map u).Perm xs) (hk : k ≠ 1)
    (h : ∀ x ∈ xs, f (u x) = k * f x) : total f xs = 0 := by
  by_cases hzero : total f xs = 0
  · exact hzero
  · apply False.elim
    apply hk
    apply Coeff.cancel k 1 _ hzero
    rw [Coeff.oneMul, ← total_scaled f f u k xs h]
    exact total_perm f p

def twist (f l : A → C) (x : A) := l x * f x

/-- On each rejected orbit the high-unit action translates the raw
    weights by one nontrivial scalar and leaves the low character fixed. -/
def Rejected (f l : A → C) (xs : List A) : Prop :=
  ∃ (u : A → A) (k : C), (xs.map u).Perm xs ∧ k ≠ 1 ∧
    ∀ x ∈ xs, f (u x) = k * f x ∧ l (u x) = l x

theorem rejected_zero (f l : A → C) (bad : List (List A))
    (h : ∀ xs ∈ bad, Rejected f l xs) :
    total f bad.flatten = 0 ∧ total (twist f l) bad.flatten = 0 := by
  induction bad with
  | nil => exact ⟨rfl, rfl⟩
  | cons xs rest ih =>
    obtain ⟨hx, ht⟩ := List.forall_mem_cons.mp h
    obtain ⟨h₁, h₂⟩ := ih ht
    obtain ⟨u, k, hp, hk, he⟩ := hx
    rw [List.flatten_cons, total_append, total_append, h₁, h₂,
      Coeff.addZero, Coeff.addZero]
    constructor
    · exact orbit_zero u k hp hk (fun x hx => (he x hx).1)
    · apply orbit_zero u k hp hk
      intro x hx
      unfold twist
      rw [(he x hx).2, (he x hx).1, exchange]

structure TateSum (A C : Type) [Coeff C] where
  raw : A → C
  low : A → C
  units : List A
  good : List A
  bad : List (List A)
  partition : units.Perm (good ++ bad.flatten)
  translates : ∀ xs ∈ bad, Rejected raw low xs

def denominator (p : TateSum A C) := total p.raw p.units
def numerator (p : TateSum A C) := total (twist p.raw p.low) p.units

theorem restrict_tate (p : TateSum A C) :
    denominator p = total p.raw p.good ∧
    numerator p = total (twist p.raw p.low) p.good := by
  obtain ⟨h₁, h₂⟩ := rejected_zero _ _ _ p.translates
  unfold denominator numerator
  rw [total_perm _ p.partition, total_perm (twist p.raw p.low) p.partition,
    total_append, total_append, h₁, h₂, Coeff.addZero, Coeff.addZero]
  exact ⟨rfl, rfl⟩

theorem constant_factor (p : TateSum A C) (k : C)
    (h : ∀ x ∈ p.good, p.low x = k) : numerator p = k * denominator p := by
  rw [(restrict_tate p).1, (restrict_tate p).2]
  have he := total_scaled (twist p.raw p.low) p.raw id k p.good
    (fun x hx => by simp only [id, twist, h x hx])
  simpa only [List.map_id] using he

/-- The branch r = b. No matching of the two raw sums is required. -/
theorem tate_constant (p : TateSum A C) (q : TateSum B C) (k : C)
    (hp : ∀ x ∈ p.good, p.low x = k) (hq : ∀ y ∈ q.good, q.low y = k) :
    numerator p * denominator q = numerator q * denominator p := by
  rw [constant_factor p k hp, constant_factor q k hq, Coeff.mulAssoc,
    Coeff.mulAssoc, Coeff.mulComm (denominator p) (denominator q)]

/-- The surviving units are parametrized by the prime module. The unknown
    common scalar for one field cancels even if it differs in the other. -/
theorem matched_factor (p : TateSum A C) (zs : List Z)
    (f l : Z → C) (u : Z → A) (k : C)
    (perm : p.good.Perm (zs.map u))
    (matched : ∀ z ∈ zs, p.raw (u z) = k * f z ∧ p.low (u z) = l z) :
    denominator p = k * total f zs ∧
    numerator p = k * total (twist f l) zs := by
  obtain ⟨hd, hn⟩ := restrict_tate p
  rw [hd, hn, total_perm _ perm, total_perm (twist p.raw p.low) perm]
  constructor
  · exact total_scaled _ _ _ _ _ (fun z hz => (matched z hz).1)
  · apply total_scaled
    intro z hz
    unfold twist
    rw [(matched z hz).2, (matched z hz).1, exchange]

/-- The branch r = i < b. The functions f and l represent just the
    matched factors within the retained class after removing its scalar. -/
theorem tate_matched (p : TateSum A C) (q : TateSum B C) (zs : List Z)
    (f l : Z → C) (u : Z → A) (v : Z → B) (k k' : C)
    (perm : p.good.Perm (zs.map u)) (perm' : q.good.Perm (zs.map v))
    (hp : ∀ z ∈ zs, p.raw (u z) = k * f z ∧ p.low (u z) = l z)
    (hq : ∀ z ∈ zs, q.raw (v z) = k' * f z ∧ q.low (v z) = l z) :
    numerator p * denominator q = numerator q * denominator p := by
  obtain ⟨hd, hn⟩ := matched_factor p zs f l u k perm hp
  obtain ⟨hd', hn'⟩ := matched_factor q zs f l v k' perm' hq
  rw [hd, hn, hd', hn', Coeff.mulAssoc, Coeff.mulAssoc k',
    exchange (total (twist f l) zs) k', exchange (total (twist f l) zs) k,
    exchange k k']

#print axioms orbit_zero
#print axioms rejected_zero
#print axioms restrict_tate
#print axioms tate_constant
#print axioms matched_factor
#print axioms tate_matched

end
end Komorebi.Transfer
