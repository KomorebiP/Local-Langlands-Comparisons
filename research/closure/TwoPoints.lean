import Std

/-!
Two-point interpolation over the binary field. Coefficients are in
ascending degree, with XOR for addition. We represent a polynomial
of degree less than n by a sequence whose coefficients vanish from n
onwards. For arbitrary sequences, shift n translates the polynomial
formed from the first n coefficients.

No polynomial identities are assumed. The coefficient recursion is
Horner evaluation at 1+T. A shift need not preserve the low coefficients
of an unbounded series, which explains the explicit input length.
-/
namespace TwoPoints

abbrev Coeff := Nat → Bool

def Low (m : Nat) (p q : Coeff) : Prop := ∀ i, i < m → p i = q i
def Bounded (n : Nat) (p : Coeff) : Prop := ∀ i, n ≤ i → p i = false
def tail (p : Coeff) : Coeff := fun i => p (i+1)

/-- Coefficients of b + (1+T)q(T). -/
def step (b : Bool) (q : Coeff) : Coeff
  | 0 => b ^^ q 0
  | i+1 => q i ^^ q (i+1)

/-- Coefficients of the sum of p(i) (1+T)^i for i < n. -/
def shift (n : Nat) : Coeff → Coeff :=
  Nat.rec (motive := fun _ => Coeff → Coeff)
    (fun _ _ => false)
    (fun _ prev p => step (p 0) (prev (tail p))) n

theorem horner (n : Nat) (p : Coeff) :
    shift (n+1) p = step (p 0) (shift n (tail p)) := rfl

theorem boundedShift (n : Nat) (p : Coeff) : Bounded n (shift n p) := by
  induction n generalizing p with
  | zero => exact fun i _ => rfl
  | succ n ih =>
    intro i hi
    cases i with
    | zero => omega
    | succ i =>
      rw [horner, step, ih (tail p) i (by omega), ih (tail p) (i+1) (by omega)]
      rfl

theorem cancelLeft (a b c : Bool) (h : (a ^^ b) = (a ^^ c)) : b = c := by
  revert h; cases a <;> cases b <;> cases c <;> decide

theorem cancelRight (a b c : Bool) (h : (a ^^ c) = (b ^^ c)) : a = b := by
  revert h; cases a <;> cases b <;> cases c <;> decide

/-- Division by the unit 1+T in a low-order jet. -/
theorem strip (k : Nat) (b : Bool) (p q : Coeff)
    (h : Low k (step b p) (step b q)) : Low k p q := by
  intro i hi
  induction i with
  | zero => exact cancelLeft _ _ _ (h 0 hi)
  | succ i ih =>
    have e := h (i+1) hi
    rw [step,step,ih (by omega)] at e
    exact cancelLeft _ _ _ e

/-- Positive coefficients of (1+T)p determine p down from the top
when p has degree < n. The extra constant b is irrelevant here. -/
theorem fromTop (n : Nat) (b c : Bool) (p q : Coeff)
    (hp : Bounded n p) (hq : Bounded n q)
    (h : Low (n+1) (step b p) (step c q)) : p = q := by
  have down (d i : Nat) (hi : n ≤ i+d) : p i = q i := by
    induction d generalizing i with
    | zero => exact (hp i hi).trans (hq i hi).symm
    | succ d ih =>
      by_cases ht : n ≤ i
      · exact (hp i ht).trans (hq i ht).symm
      have e := h (i+1) (by omega)
      rw [step, step, ih (i+1) (by omega)] at e
      exact cancelRight _ _ _ e
  funext i
  exact down n i (by omega)

/-- Translation loses no information if all n output coefficients
are given. The source coefficients past n play no part. -/
theorem fullJet (n : Nat) (p q : Coeff)
    (h : Low n (shift n p) (shift n q)) : Low n p q := by
  induction n generalizing p q with
  | zero => intro i hi; omega
  | succ n ih =>
    rw [horner, horner] at h
    have e := fromTop n _ _ _ _ (boundedShift n _) (boundedShift n _) h
    intro i hi
    cases i with
    | zero =>
      have hc := h 0 (by omega)
      rw [step, step, e] at hc
      exact cancelRight _ _ _ hc
    | succ j =>
      exact ih (tail p) (tail q) (fun i _ => congrFun e i) j (by omega)

/-- The m-jet at zero and the k-jet at one determine every coefficient
of a polynomial of degree < m+k. Here we work on coefficient windows. -/
theorem window (m k : Nat) (p q : Coeff) (h₀ : Low m p q)
    (h₁ : Low k (shift (m+k) p) (shift (m+k) q)) : Low (m+k) p q := by
  induction m generalizing p q with
  | zero =>
    rw [Nat.zero_add] at h₁ ⊢
    exact fullJet _ _ _ h₁
  | succ m ih =>
    rw [Nat.succ_add, horner, horner, h₀ 0 (by omega)] at h₁
    have ht : Low m (tail p) (tail q) := fun i hi => h₀ (i+1) (by omega)
    have e := ih (tail p) (tail q) ht (strip k _ _ _ h₁)
    intro i hi
    cases i with
    | zero => exact h₀ _ (by omega)
    | succ j => exact e j (by omega)

theorem uniqueness (m k : Nat) (p q : Coeff)
    (hp : Bounded (m+k) p) (hq : Bounded (m+k) q)
    (h₀ : Low m p q) (h₁ : Low k (shift (m+k) p) (shift (m+k) q)) : p = q := by
  funext i
  by_cases h : i < m+k
  · exact window m k p q h₀ h₁ i h
  · exact (hp i (by omega)).trans (hq i (by omega)).symm

theorem doubleZero (m : Nat) (p : Coeff) (hp : Bounded (2*m) p)
    (h₀ : ∀ i, i < m → p i = false)
    (h₁ : ∀ i, i < m → shift (2*m) p i = false) : ∀ i, p i = false := by
  let z : Coeff := fun _ => false
  have hz (d : Nat) : shift d z = z := by
    induction d with
    | zero => rfl
    | succ d ih =>
      rw [horner, show tail z = z from rfl, ih]
      funext i
      cases i <;> rfl
  rw [show 2*m = m+m by omega] at hp h₁
  have e := uniqueness m m p z hp (fun _ _ => rfl) h₀ (by rw [hz]; exact h₁)
  exact fun i => congrFun e i

/-- Coefficients of b + T p(T). -/
def prepend (b : Bool) (p : Coeff) : Coeff
  | 0 => b
  | i+1 => p i

theorem tailStep (b : Bool) (p : Coeff) : tail (step b p) = step (p 0) (tail p) := by
  funext i
  cases i <;> rfl

theorem conjugate (b c : Bool) (p : Coeff) :
    step (b ^^ c) (prepend c p) = prepend b (step c p) := by
  funext i
  cases i with
  | zero => cases b <;> cases c <;> rfl
  | succ i => cases i <;> rfl

/-- In characteristic two, translation carries b + (1+T)p(T) to
b + T p(1+T). The degree hypothesis protects the last coefficient. -/
theorem shiftedStep (n : Nat) (b : Bool) (p : Coeff) (hp : Bounded n p) :
    shift (n+1) (step b p) = prepend b (shift n p) := by
  induction n generalizing b p with
  | zero =>
    rw [horner, step, hp 0 (by omega)]
    funext i
    cases i with
    | zero => cases b <;> rfl
    | succ i => rfl
  | succ n ih =>
    have ht : Bounded n (tail p) := fun i hi => hp (i+1) (by omega)
    rw [horner, step, tailStep, ih (p 0) (tail p) ht, conjugate, horner]

theorem twice (n : Nat) (p : Coeff) : Low n (shift n (shift n p)) p := by
  induction n generalizing p with
  | zero => intro i hi; omega
  | succ n ih =>
    rw [horner n p, shiftedStep n (p 0) _ (boundedShift n _)]
    intro i hi
    cases i with
    | zero => rfl
    | succ i => exact ih (tail p) i (by omega)

/-- Coefficients of the formal quotient (q(T)+b)/(1+T).
Each coefficient is a running sum in the binary field. -/
def divide (b : Bool) (q : Coeff) (i : Nat) : Bool :=
  Nat.rec (motive := fun _ => Bool) (b ^^ q 0)
    (fun j prev => prev ^^ q (j+1)) i

theorem divideCorrect (b : Bool) (q : Coeff) : step b (divide b q) = q := by
  have hx (u v : Bool) : (u ^^ (u ^^ v)) = v := by cases u <;> cases v <;> rfl
  funext i
  cases i with
  | zero => exact hx b (q 0)
  | succ j => exact hx (divide b q j) (q (j+1))

/-- Remove the prescribed constant at zero, divide by T, and repeat.
At the other point the same division is by the unit 1+T. -/
def interpolate (m k : Nat) : Coeff → Coeff → Coeff :=
  Nat.rec (motive := fun _ => Coeff → Coeff → Coeff)
    (fun _ q => shift k q)
    (fun _ prev p q => prepend (p 0) (prev (tail p) (divide (p 0) q))) m

theorem fits (m k : Nat) (p q : Coeff) :
    Bounded (m+k) (interpolate m k p q) ∧
    Low m (interpolate m k p q) p ∧
    Low k (shift (m+k) (interpolate m k p q)) q := by
  induction m generalizing p q with
  | zero =>
    rw [Nat.zero_add]
    exact ⟨boundedShift k q, fun i hi => by omega, twice k q⟩
  | succ m ih =>
    let r := interpolate m k (tail p) (divide (p 0) q)
    have hr : interpolate (m+1) k p q = prepend (p 0) r := rfl
    rw [hr, Nat.succ_add]
    obtain ⟨h₁,h₂,h₃⟩ := ih (tail p) (divide (p 0) q)
    refine ⟨?_,?_,?_⟩
    · intro i hi
      cases i with
      | zero => omega
      | succ i => exact h₁ i (by omega)
    · intro i hi
      cases i with
      | zero => rfl
      | succ i => exact h₂ i (by omega)
    · rw [horner]
      change Low k (step (p 0) (shift (m+k) r)) q
      intro i hi
      have e := congrFun (divideCorrect (p 0) q) i
      refine Eq.trans ?_ e
      cases i with
      | zero => exact congrArg (fun v => p 0 ^^ v) (h₃ 0 hi)
      | succ i =>
        have ha : shift (m+k) r i = divide (p 0) q i := h₃ i (by omega)
        have hb : shift (m+k) r (i+1) = divide (p 0) q (i+1) := h₃ (i+1) hi
        rw [step, step, ha, hb]

theorem reconstruct (m k : Nat) (p : Coeff) (hp : Bounded (m+k) p) :
    interpolate m k p (shift (m+k) p) = p := by
  obtain ⟨h,h₀,h₁⟩ := fits m k p (shift (m+k) p)
  exact uniqueness m k _ _ h hp h₀ h₁


#print axioms horner
#print axioms boundedShift
#print axioms cancelLeft
#print axioms cancelRight
#print axioms strip
#print axioms fromTop
#print axioms fullJet
#print axioms window
#print axioms uniqueness
#print axioms doubleZero
#print axioms tailStep
#print axioms conjugate
#print axioms shiftedStep
#print axioms twice
#print axioms divideCorrect
#print axioms fits
#print axioms reconstruct

end TwoPoints
