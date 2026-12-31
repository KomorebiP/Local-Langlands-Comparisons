import Std

/-!
A lower bound for adaptive character queries. On the quadratic coset of
primitive characters, each response differs by a sign from a known base
response. A strategy may choose its next probe from the entire prefix.
-/
namespace BinaryLL.Minimal

def words : Nat → List (List Bool)
  | 0 => [[]]
  | n+1 => (words n).map (false :: ·) ++ (words n).map (true :: ·)

theorem count (n) : (words n).length = 2^n := by
  induction n with
  | zero => rfl
  | succ n ih => simp [words, ih, Nat.pow_succ, Nat.mul_two]

theorem complete (n) (w : List Bool) (hw : w.length = n) : w ∈ words n := by
  induction n generalizing w with
  | zero => simp_all [words]
  | succ n ih =>
    cases w with
    | nil => simp at hw
    | cons x xs =>
      have ht := ih xs (by simpa using hw)
      cases x <;> simp [words,ht]

theorem image_nodup {α β : Type} (l : List α) (f : α → β) (nd : l.Nodup)
    (inj : ∀ x ∈ l, ∀ y ∈ l, f x = f y → x = y) : (l.map f).Nodup := by
  induction l with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨hx, ht⟩ := List.nodup_cons.mp nd
    apply List.nodup_cons.mpr
    constructor
    · intro h
      obtain ⟨y,hy,e⟩ := List.mem_map.mp h
      exact hx ((inj y (by simp [hy]) x (by simp) e) ▸ hy)
    · exact ih ht (fun a ha b hb => inj a (by simp [ha]) b (by simp [hb]))

theorem distinct (n) : (words n).Nodup := by
  induction n with
  | zero => simp [words]
  | succ n ih =>
    rw [words,List.nodup_append]
    refine ⟨image_nodup _ _ ih ?_, image_nodup _ _ ih ?_, ?_⟩
    · simp
    · simp
    · intro a ha b hb
      obtain ⟨_,_,rfl⟩ := List.mem_map.mp ha
      obtain ⟨_,_,rfl⟩ := List.mem_map.mp hb
      simp

/-- On 2^k independent quadratic perturbations the complete transcript
is a list of q signs. The choice of the next probe can be adaptive. -/
theorem sign_bound {k q : Nat} (answers : List Bool → List Bool)
    (lengths : ∀ x ∈ words k, (answers x).length = q)
    (separates : ∀ x ∈ words k, ∀ y ∈ words k, answers x = answers y → x = y) :
    k ≤ q := by
  have h := image_nodup (words k) answers (distinct k) separates
  have hs : (words k).map answers ⊆ words q := by
    intro w hw
    obtain ⟨x,hx,rfl⟩ := List.mem_map.mp hw
    exact complete q _ (lengths x hx)
  have le := h.length_le_of_subset hs
  rw [List.length_map,count,count] at le
  exact Nat.le_of_not_gt (fun e => Nat.not_lt_of_le le (Nat.pow_lt_pow_right (by decide) e))

/-- For rank eight the three free signs are on generators 1,3,5.
The value at generator 7 is fixed by primitivity. -/
theorem two_fail (answers : List Bool → List Bool)
    (len : ∀ x ∈ words 3, (answers x).length = 2) :
    ¬ (∀ x ∈ words 3, ∀ y ∈ words 3, answers x = answers y → x = y) := by
  intro h
  have := sign_bound answers len h
  omega

end BinaryLL.Minimal
