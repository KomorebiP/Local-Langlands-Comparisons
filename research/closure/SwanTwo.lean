import Std

/-! Integer and finite parts of the rank-eight Swan-two argument.
The local representation theory stays in LowerLayers.tex. -/
namespace SwanTwo

theorem displacement (d : Int → Int)
    (period : ∀ i, d (i+8) = d i) (step : ∀ i, d (i+2) ≤ d i)
    (residues : ∀ i, (d (i+1) - d i) % 2 = 0)
    (sign : ∀ i, ∃ j : Int, j % 2 = i % 2 ∧ d (j+1) - d j < 2) :
    ∀ i, d i = d 0 := by
  have cyc (i : Int) : d (i+2) = d i := by
    have := period i
    have h1 := step i
    have h2 := step (i+2)
    have h3 := step (i+4)
    have h4 := step (i+6)
    rw [show i+2+2 = i+4 by omega] at h2
    rw [show i+4+2 = i+6 by omega] at h3
    rw [show i+6+2 = i+8 by omega] at h4
    omega
  have rep (i : Int) : ∀ z : Int, d (i%2 + 2*z) = d (i%2) := by
    intro z
    have plus (n : Nat) (a : Int) : d (a + 2*↑n) = d a := by
      induction n with
      | zero => simp
      | succ k ih =>
        rw [show a + 2*↑(k+1) = a + 2*↑k + 2 by omega, cyc]
        exact ih
    cases z with
    | ofNat n => exact plus n _
    | negSucc n =>
      have h := plus (n+1) (i%2 + 2*Int.negSucc n)
      rw [show i%2 + 2*Int.negSucc n + 2*↑(n+1) = i%2 by omega] at h
      exact h.symm
  have norm (i : Int) : d i = d (i%2) := by
    have h := rep i (i/2)
    rwa [show i%2 + 2*(i/2) = i by omega] at h
  have le (i : Int) : d (i+1) ≤ d i := by
    obtain ⟨j, hj, hs⟩ := sign i
    rw [norm j, norm (j+1), hj, show (j+1)%2 = (i+1)%2 by omega,
        ← norm i, ← norm (i+1)] at hs
    have := residues i
    omega
  have eq : d 1 = d 0 := by
    have := le 0
    have h := le 1
    have h' := cyc 0
    change d 1 ≤ d 0 at this
    change d 2 ≤ d 1 at h
    change d 2 = d 0 at h'
    omega
  intro i
  rw [norm]
  rcases (show i%2 = 0 ∨ i%2 = 1 by omega) with h | h <;> rw [h] <;> simp [eq]

theorem exceptionalConductor (s : Nat) (lower : 6 ≤ s) (upper : s ≤ 8)
    (twistIso : Prop) (converse : s % 2 = 0 → twistIso)
    (free : ¬ twistIso) : s = 7 := by
  have : s % 2 ≠ 0 := fun h => free (converse h)
  omega

inductive Lift where
  | repeated (i : Fin 4)
  | exceptional (i : Fin 8)
  | quadratic (i : Fin 12)
  deriving DecidableEq

structure Data where
  s : Nat
  w : Nat
  g : Nat
  deriving DecidableEq

/-- Exponents of a primitive 48th root for each centered lift. -/
def profile : Lift → Data
  | .repeated i => ⟨6, 12*i.val, (24+36*i.val)%48⟩
  | .exceptional i => ⟨7, (120-2*(3+6*i.val))%48, 3+6*i.val⟩
  | .quadratic i => ⟨8, 4*i.val, (192-16*i.val)%48⟩

def admissible (x : Data) : Prop :=
  x.w < 48 ∧ x.g < 48 ∧
  ((x.s = 6 ∧ x.w % 12 = 0 ∧ x.g = (24+3*x.w)%48) ∨
   (x.s = 7 ∧ x.g % 6 = 3 ∧ (x.w+2*x.g)%48 = 24) ∨
   (x.s = 8 ∧ x.w % 4 = 0 ∧ (x.g+4*x.w)%48 = 0))

theorem sound (l : Lift) : admissible (profile l) := by
  cases l <;> simp [admissible, profile] <;> omega

theorem complete (x : Data) (h : admissible x) : ∃ l, profile l = x := by
  rcases x with ⟨s,w,g⟩
  simp only [admissible] at h
  rcases h with ⟨hw,hg,h|h|h⟩
  · refine ⟨.repeated ⟨w/12, by omega⟩, ?_⟩
    simp [profile]; omega
  · refine ⟨.exceptional ⟨g/6, by omega⟩, ?_⟩
    simp [profile]; omega
  · refine ⟨.quadratic ⟨w/4, by omega⟩, ?_⟩
    simp [profile]; omega

theorem unique (x y : Lift) (h : profile x = profile y) : x = y := by
  cases x <;> cases y <;> simp [profile] at * <;> omega

def act (k : Nat) : Lift → Lift
  | .repeated i => .repeated ⟨(i.val+k)%4, by omega⟩
  | .exceptional i => .exceptional ⟨(i.val+7*k)%8, by omega⟩
  | .quadratic i => .quadratic ⟨(i.val+3*k)%12, by omega⟩

theorem equivariant (k : Nat) (x : Lift) :
    profile (act k x) =
    ⟨(profile x).s, ((profile x).w+12*k)%48,
      ((profile x).g+6*(profile x).s*k)%48⟩ := by
  cases x <;> simp [profile, act] <;> omega

theorem stabilizer (k : Nat) (x : Lift) :
    act k x = x ↔ k % (if (profile x).s = 7 then 8 else 4) = 0 := by
  cases x <;> simp [act, profile, Fin.ext_iff] <;> omega

#print axioms displacement
#print axioms exceptionalConductor
#print axioms sound
#print axioms complete
#print axioms unique
#print axioms equivariant
#print axioms stabilizer
end SwanTwo

