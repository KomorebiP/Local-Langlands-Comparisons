import Std

/-!
Swan nine, §§15.4–15.5. We separate three inputs from the algebra they
entail. The representation rings carry rank and the phase of the tensor
product with the chosen test. Quadratic induction supplies the image of
the trivial representation and the dimension-zero phase law. Tame
restriction supplies the odd power identity. No Weil group, field tower
or numerical table of local constants is postulated to be correct here.
-/

set_option autoImplicit false
namespace BinaryLL.Tower
open Lean.Grind

section Induction
attribute [local instance] Semiring.natCast
variable {A B C D : Type} [CommRing A] [CommRing B] [CommRing C] [CommRing D]
variable {P : Type} [Field P]

/-- W(x) is the phase of x tensored with the fixed test over this field. -/
structure Datum (A P : Type) [CommRing A] [Field P] where
  rank : A → Int
  rank_one : rank 1 = 1
  rank_sub : ∀ x y, rank (x-y) = rank x - rank y
  W : A → P
  zero : W 0 = 1
  add : ∀ x y, W (x+y) = W x * W y

/-- The induction law on virtual classes is only used at rank zero. -/
structure Step (U : Datum A P) (V : Datum B P) where
  ind : A → B
  kappa : B
  add : ∀ x y, ind (x+y) = ind x + ind y
  one : ind 1 = 1 + kappa
  rank : ∀ x, V.rank (ind x) = 2 * U.rank x
  phase : ∀ x, U.rank x = 0 → V.W (ind x) = U.W x

def ratio (U : Datum A P) (x : A) (r : Nat) := U.W x / (U.W 1)^r

theorem rank_nat (U : Datum A P) (n : Nat) : U.rank n = (n : Int) := by
  induction n with
  | zero =>
    rw [Semiring.natCast_zero, ← show (1:A)-1 = 0 by grind, U.rank_sub]
    omega
  | succ n ih =>
    have h := U.rank_sub ((n : A)+1) 1
    rw [show (n:A) + 1 - 1 = n by grind, U.rank_one, ih] at h
    rw [Semiring.natCast_succ]
    omega

theorem phase_nat (U : Datum A P) (x : A) (n : Nat) :
    U.W ((n : A) * x) = (U.W x)^n := by
  induction n with
  | zero =>
    rw [Semiring.natCast_zero, Semiring.zero_mul, U.zero, Semiring.pow_zero]
  | succ n ih =>
    rw [Semiring.natCast_succ, Semiring.right_distrib, Semiring.one_mul,
        U.add, ih, Semiring.pow_succ]

theorem phase_nonzero (U : Datum A P) (x : A) : U.W x ≠ 0 := by
  have h := U.add (-x) x
  rw [Ring.neg_add_cancel, U.zero] at h
  grind

theorem phase_sub (U : Datum A P) (x y : A) :
    U.W (x-y) = U.W x / U.W y := by
  have h := U.add (x-y) y
  rw [show x-y+y=x by grind] at h
  rw [Field.div_eq_mul_inv, h, Semiring.mul_assoc,
    Field.mul_inv_cancel (phase_nonzero U y), Semiring.mul_one]

theorem normalized (U : Datum A P) (x : A) (r : Nat) :
    ratio U x r = U.W (x-r) := by
  have h := phase_nat U 1 r
  rw [Semiring.mul_one] at h
  rw [phase_sub, h]
  rfl

theorem induced_nat {U : Datum A P} {V : Datum B P} (j : Step U V)
    (r : Nat) : j.ind r = (r:B) * (1 + j.kappa) := by
  induction r with
  | zero =>
    rw [Semiring.natCast_zero, Semiring.natCast_zero, Semiring.zero_mul]
    have h := j.add 0 0
    rw [Semiring.add_zero] at h
    grind
  | succ r ih =>
    rw [Semiring.natCast_succ, j.add, ih, j.one, Semiring.natCast_succ]
    grind

/-- Ind(U)-2r = Ind(U-r) + r(kappa-1). -/
theorem centered_induction {U : Datum A P} {V : Datum B P} (j : Step U V)
    (x : A) (r : Nat) :
    j.ind x - ((2*r:Nat):B) = j.ind (x-r) + (r:B)*(j.kappa-1) := by
  have h := j.add (x-r) r
  rw [show x-r+r=x by grind, induced_nat] at h
  rw [h, show 2*r=r+r by omega, Semiring.natCast_add]
  grind

theorem step_ratio {U : Datum A P} {V : Datum B P} (j : Step U V)
    (x : A) (r : Nat) (hr : U.rank x = r) :
    ratio V (j.ind x) (2*r) = ratio U x r * (ratio V j.kappa 1)^r := by
  have hzero : U.rank (x-r) = 0 := by
    rw [U.rank_sub, hr, rank_nat]
    omega
  rw [normalized, centered_induction, V.add, j.phase _ hzero, phase_nat,
    normalized, normalized, Semiring.natCast_one]

theorem four_quotients {U : Datum A P} {V : Datum B P}
    {W : Datum C P} {Z : Datum D P} (j₂ : Step U V) (j₁ : Step V W)
    (j₀ : Step W Z) (a : A) (ha : U.rank a = 1) :
    ratio Z (j₀.ind (j₁.ind (j₂.ind a))) 8 =
      ratio U a 1 * ratio V j₂.kappa 1 * (ratio W j₁.kappa 1)^2 *
        (ratio Z j₀.kappa 1)^4 := by
  have h₂ : V.rank (j₂.ind a) = (2:Nat) := by rw [j₂.rank, ha]; decide
  have h₁ : W.rank (j₁.ind (j₂.ind a)) = (4:Nat) := by rw [j₁.rank, h₂]; decide
  rw [show 8=2*4 by decide, step_ratio j₀ _ 4 h₁,
      show 4=2*2 by decide, step_ratio j₁ _ 2 h₂,
      show 2=2*1 by decide, step_ratio j₂ _ 1 ha]
  grind



theorem sign_odd_power (s : P) (hs : s^2 = 1) (n : Nat) :
    s^(2*n+1) = s := by
  have even : s^(2*n) = 1 := by
    induction n with
    | zero => rw [Nat.mul_zero, Semiring.pow_zero]
    | succ n ih =>
      rw [Nat.mul_succ, Semiring.pow_add, ih, hs]
      grind
  rw [Semiring.pow_succ, even, Semiring.one_mul]

theorem quotient_criterion (U : Datum A P) (x y : A) (r : Nat)
    (s : P) (hs : s^2 = 1) (n : Nat) (tame : U.W (x-y) = s^(2*n+1)) :
    s = 1 ↔ ratio U x r = ratio U y r := by
  rw [sign_odd_power _ hs] at tame
  rw [← tame, normalized, normalized]
  have h := U.add (x-y) (y-r)
  rw [show x-y+(y-r) = x-r by grind] at h
  rw [h]
  constructor
  · intro e
    rw [e, Semiring.one_mul]
  · intro e
    have h' := congrArg (fun t => t * (U.W (y-r))⁻¹) e
    rw [Semiring.mul_assoc, Field.mul_inv_cancel (phase_nonzero _ _), Semiring.mul_one] at h'
    exact h'

/-- The exact residual sign criterion. The two inputs beyond induction
are the ground square identity and the virtual tame restriction law. -/
theorem tower_criterion {U : Datum A P} {V : Datum B P}
    {W : Datum C P} {Z : Datum D P} (j₂ : Step U V) (j₁ : Step V W)
    (j₀ : Step W Z) (a : A) (ha : U.rank a = 1) (S : D)
    (s : P) (hs : s^2 = 1) (n : Nat)
    (tame : Z.W (j₀.ind (j₁.ind (j₂.ind a)) - S) = s^(2*n+1)) :
    s = 1 ↔ ratio U a 1 * ratio V j₂.kappa 1 * (ratio W j₁.kappa 1)^2 *
        (ratio Z j₀.kappa 1)^4 = ratio Z S 8 := by
  rw [← four_quotients j₂ j₁ j₀ a ha]
  exact quotient_criterion Z _ _ 8 s hs n tame

/-- One Mackey summand. The paired classes downstairs have the difference
displayed by the projection formula. The phase comparison is supplied only
on their induced difference. -/
theorem line_contribution (U : Datum A P) (V : Datum B P)
    (ind : A → B) (x y : A) (u v : B) (project : u-v = ind (x-y))
    (transfer : V.W (ind (x-y)) = U.W (x-y)) :
    V.W u / V.W v = U.W x / U.W y := by
  rw [← phase_sub, ← phase_sub, project, transfer]

/-- Combine the individual line contributions, allowing different
inducing fields in the same list. -/
theorem line_product (U : Datum A P) (xs : List (A × A × P))
    (line : ∀ x ∈ xs, U.W x.1 / U.W x.2.1 = x.2.2) :
    U.W ((xs.map Prod.fst).sum - (xs.map (fun x => x.2.1)).sum) =
      (xs.map (fun x => x.2.2)).prod := by
  induction xs with
  | nil =>
    simp only [List.map_nil, List.sum_nil, List.prod_nil]
    rw [show (0:A)-0=0 by grind, U.zero]
  | cons x xs ih =>
    have h := line x (by simp)
    rw [← phase_sub] at h
    have e := ih (fun y hy => line y (by simp [hy]))
    simp only [List.map_cons, List.sum_cons, List.prod_cons]
    rw [show ∀ t z : A, x.1+t-(x.2.1+z) = (x.1-x.2.1)+(t-z) by intros; grind]
    rw [U.add, h, e]

end Induction

section Translation
variable {F : Type} [Field F] [IsCharP F 2]

/-- Principal units modulo T¹⁰ with no terms below four or at five. -/
structure Jet (F : Type) where
  c4 : F
  c6 : F
  c7 : F
  c8 : F
  c9 : F

def fifth (z d : F) : Jet F := ⟨0,z*d,z*d^2,z*d^3,0⟩
def third (z d : F) : Jet F := ⟨z*d,0,z*d^4+z^2*d,z*d^5,0⟩

/-- The coefficient of T^n in (1+dT)^k by repeated multiplication. -/
def binPow (d : F) : Nat → Nat → F
  | 0, n => if n = 0 then 1 else 0
  | k+1, 0 => binPow d k 0
  | k+1, n+1 => binPow d k (n+1) + d * binPow d k n

def shift (a : Nat → F) (b : F) (k n : Nat) : F :=
  if k ≤ n then b * a (n-k) else 0

def timesJet (a : Nat → F) (v : Jet F) (n : Nat) : F :=
  a n + shift a v.c4 4 n + shift a v.c6 6 n + shift a v.c7 7 n +
    shift a v.c8 8 n + shift a v.c9 9 n

/-- Clear the denominator (1+dT)^k(1+zT^k) of the translated ratio. -/
def isQuotient (k : Nat) (z d : F) (v : Jet F) :=
  ∀ n : Fin 10,
    timesJet (fun m => binPow d k m + shift (binPow d k) z k m) v n =
      binPow d k n + (if k = n.val then z else 0)

theorem fifth_quotient (z d : F) : isQuotient 5 z d (fifth z d) := by
  simp [isQuotient, Fin.forall_fin_succ, timesJet, fifth, shift, binPow]
  grind

theorem third_quotient (z d : F) : isQuotient 3 z d (third z d) := by
  simp [isQuotient, Fin.forall_fin_succ, timesJet, third, shift, binPow]
  grind


def mulJet (x y : Jet F) : Jet F :=
  ⟨x.c4+y.c4, x.c6+y.c6, x.c7+y.c7, x.c8+y.c8+x.c4*y.c4, x.c9+y.c9⟩

def fr (x : F) : Nat → F
  | 0 => x
  | n+1 => (fr x n)^2

def conjJet (v : Jet F) (n : Nat) : Jet F :=
  ⟨fr v.c4 n, fr v.c6 n, fr v.c7 n, fr v.c8 n, fr v.c9 n⟩

def normJet (v : Jet F) : Nat → Jet F
  | 0 => ⟨0,0,0,0,0⟩
  | n+1 => mulJet (normJet v n) (conjJet v n)

/-- A sum of Frobenius conjugates with variable coefficients. -/
def linearized (c : Nat → F) (x : F) : Nat → F
  | 0 => 0
  | n+1 => linearized c x n + c n * fr x n

def tr (x : F) (n : Nat) : F := linearized (fun _ => 1) x n

omit [IsCharP F 2] in
theorem fr_mul (x y : F) (n : Nat) : fr (x*y) n = fr x n * fr y n := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [fr, ih, CommSemiring.mul_pow]

omit [IsCharP F 2] in
theorem eliminate_last (c : Nat → F) (x y : F) (m n : Nat) :
    linearized (fun i => c i * (fr y i - fr y m)) x n =
    linearized c (x*y) n - fr y m * linearized c x n := by
  induction n with
  | zero => simp only [linearized]; grind
  | succ n ih => simp only [linearized, ih, fr_mul]; grind

/-- Frobenius has order at least n. For a field of 2^n elements one
can use a generator of its cyclic multiplicative group as the witness. -/
def degree (F : Type) [Field F] (n : Nat) : Prop :=
  ∀ m : Nat, 0 < m → m < n → ∃ y : F, fr y m ≠ y

omit [IsCharP F 2] in
theorem independence (m : Nat) (h : degree F (m+1)) (c : Nat → F)
    (ann : ∀ x, linearized c x (m+1) = 0) : c 0 = 0 := by
  induction m generalizing c with
  | zero =>
    have e := ann 1
    simp only [linearized, fr] at e
    grind
  | succ m ih =>
    obtain ⟨y,hy⟩ := h (m+1) (by omega) (by omega)
    let d : Nat → F := fun i => c i * (fr y i - fr y (m+1))
    have e : ∀ x, linearized d x (m+1) = 0 := by
      intro x
      have e' : linearized d x (m+1+1) = 0 := by
        unfold d
        rw [eliminate_last, ann, ann]
        grind
      have last : d (m+1) = 0 := by unfold d; grind
      rw [linearized, last] at e'
      grind
    have h' : degree F (m+1) := fun i hi hlt => h i hi (by omega)
    have h₀ : c 0 * (y - fr y (m+1)) = 0 := ih h' d e
    grind

omit [IsCharP F 2] in
theorem trace_pairing (n : Nat) (hn : 0 < n) (h : degree F n) (a : F) (ha : a ≠ 0) :
    ∃ z : F, tr (z*a) n ≠ 0 := by
  cases n with
  | zero => omega
  | succ n =>
    apply Classical.byContradiction
    intro h₀
    have e : ∀ x : F, linearized (fun _ => 1) x (n+1) = 0 := by
      intro x
      apply Classical.byContradiction
      intro hx
      apply h₀
      refine ⟨x*a⁻¹, ?_⟩
      rw [Semiring.mul_assoc, Field.inv_mul_cancel ha, Semiring.mul_one]
      exact hx
    have h₁ : (1:F) = 0 := independence n h _ e
    grind


def jetCoeff (v : Jet F) : Nat → F
  | 0 => 1
  | 4 => v.c4
  | 6 => v.c6
  | 7 => v.c7
  | 8 => v.c8
  | 9 => v.c9
  | _ => 0

omit [IsCharP F 2] in
theorem jet_product (v w : Jet F) :
    ∀ n : Fin 10, jetCoeff (mulJet v w) n = timesJet (jetCoeff v) w n := by
  simp [Fin.forall_fin_succ, jetCoeff, mulJet, timesJet, shift]
  grind

omit [IsCharP F 2] in
theorem norm_grades (v : Jet F) (n : Nat) :
    (normJet v n).c4 = tr v.c4 n ∧
    (normJet v n).c6 = tr v.c6 n ∧
    (normJet v n).c7 = tr v.c7 n ∧
    (normJet v n).c9 = tr v.c9 n := by
  unfold tr
  induction n with
  | zero => exact ⟨rfl,rfl,rfl,rfl⟩
  | succ n ih =>
    simp only [normJet, mulJet, conjJet, linearized, Semiring.one_mul]
    grind

omit [IsCharP F 2] in
theorem trace_zero (n : Nat) : tr (0:F) n = 0 := by
  have e : ∀ m : Nat, fr (0:F) m = 0 := by
    intro m
    induction m with
    | zero => rfl
    | succ m ih => rw [fr, ih]; grind
  unfold tr
  induction n with
  | zero => rfl
  | succ n ih => rw [linearized, e, ih]; grind

/- The grade-eight cross term does not enter the displayed coefficients. -/
omit [IsCharP F 2] in
theorem norm_values (z d : F) (n : Nat) :
    let p := normJet (fifth z d) n
    let q := normJet (third z d) n
    p.c4 = 0 ∧ p.c7 + p.c9 = tr (z*d^2) n ∧
      q.c6 = 0 ∧ q.c4 + q.c9 = tr (z*d) n := by
  obtain ⟨a, _, b, c⟩ := norm_grades (fifth z d) n
  obtain ⟨e, f, _, g⟩ := norm_grades (third z d) n
  dsimp only
  rw [a, b, c, e, f, g]
  simp only [fifth, third, trace_zero, Semiring.add_zero, and_self]

/-- These are coefficient witnesses in every positive degree. Only the
first combination is the actual sign exponent on the 32 labels with
nonzero quadratic coefficient. The second combination would require
nontrivial grade four and does not apply to the other six labels. -/
theorem coefficient_witnesses (n : Nat) (hn : 0 < n) (h : degree F n)
    (d : F) (hd : d ≠ 0) :
    (∃ z : F, isQuotient 5 z d (fifth z d) ∧
      (normJet (fifth z d) n).c7 + (normJet (fifth z d) n).c9 ≠ 0) ∧
    (∃ z : F, isQuotient 3 z d (third z d) ∧
      (normJet (third z d) n).c4 + (normJet (third z d) n).c9 ≠ 0) := by
  obtain ⟨u,hu⟩ := trace_pairing n hn h (d^2) (by grind)
  obtain ⟨v,hv⟩ := trace_pairing n hn h d hd
  constructor
  · exact ⟨u, fifth_quotient u d, by rw [(norm_values u d n).2.1]; exact hu⟩
  · exact ⟨v, third_quotient v d, by rw [(norm_values v d n).2.2.2]; exact hv⟩

/-- At H(g1) of exponent 4 or 12 modulo sixteen, H(g2) is minus one
and H(g4) is plus one. The grade-four coefficient cannot obstruct these. -/
theorem six_exponents (k : Nat) (hk : k = 4 ∨ k = 12) :
    2*k % 16 = 8 ∧ 4*k % 16 = 0 := by omega

omit [IsCharP F 2] in
theorem third_ninth_zero (z d : F) (n : Nat) :
    (normJet (third z d) n).c9 = 0 := by
  rw [(norm_grades _ _).2.2.2]
  exact trace_zero n

end Translation
end BinaryLL.Tower

