import Std

/-!
Numerical implications for rank two and quartics. The hypotheses encode
the jump restrictions and valuation formulas supplied in the manuscript.
All slopes are compared by clearing positive denominators. In the quartic
case w is four times the untwisted slope and w' is four times the twisted
slope. Local field and representation theory remain external.
-/
set_option autoImplicit false
namespace BinaryLL.Breaks

/-- A positive integral break at most 3/2 is one. -/
theorem positive_break (k : Nat) (hp : 0 < k) (hb : 2*k ≤ 3) : k = 1 := by
  omega

/-- After tame ramification index three the projective jump is at most 9/2.
A nontrivial grade action excludes multiples of three. -/
theorem rank_two_jump (j : Nat) (hb : 2*j ≤ 9)
    (ho : j % 2 = 1) (ht : j % 3 ≠ 0) : j = 1 := by
  omega

/-- The square of the inducing line has break 4, incompatible with the
two possible breaks of the determinant times the quotient. -/
theorem rank_two_impossible (j b c : Nat) (hb : 2*j ≤ 9)
    (ho : j % 2 = 1) (ht : j % 3 ≠ 0)
    (line : b+j = 9) (square : 2*c = b)
    (det : c ≤ j ∨ c+j = 2*3) : False := by
  have := rank_two_jump j hb ho ht
  omega

/-- Over the weak quadratic, 2y-1 is the break of the inducing line. -/
theorem weak_quadratic (twiceY b : Nat) (s : twiceY = 3 ∨ twiceY = 4)
    (h : b+1 = twiceY) :
    (b = 2 ∨ b = 3) ∧ 2 ≤ b ∧ 5*2 < 3*4 := by omega

def slopes (w : Nat) : Prop := w = 6 ∨ w = 7 ∨ w = 9

/-- An unramified induction of nontrivial degree dividing both 4 and w. -/
theorem unramified_degree (w d : Nat) (sw : slopes w) (h : 1 < d)
    (hd : d ∣ 4) (hw : d ∣ w) : d = 2 ∧ w = 6 := by
  have h4 := Nat.le_of_dvd (by decide : 0 < 4) hd
  have hh : d = 2 ∨ d = 3 ∨ d = 4 := by omega
  unfold slopes at sw
  rcases hh with h2 | h3 | h4 <;> subst d <;> omega

/-- In the two-block case a quadratic jump of two forces y=9/4,
so the upper break is 5/2 and the low break 9/8 is strictly below half. -/
theorem two_blocks (w twiceB : Nat) (sw : slopes w) (h : 4*2 < w)
    (hb : twiceB+4 = w) : w = 9 ∧ twiceB = 5 ∧ 2*9 < 4*twiceB := by
  unfold slopes at sw
  omega

theorem tame_cubic_jumps (j : Nat) (hb : j < 6)
    (ho : j % 2 = 1) (ht : j % 3 ≠ 0) : j = 1 ∨ j = 5 := by
  omega

/-- At the first permutation jump 1/3 the contact and inducing break
bounds are strict. -/
theorem first_permutation_jump (w w' b c : Nat) (sw : slopes w)
    (hm : w ≤ w') (hb : b+1 = w') (hc : 6 ≤ c+4) :
    5 ≤ b ∧ 2 ≤ c ∧ 4 < 3*c := by
  unfold slopes at sw
  omega

/-- At the second permutation jump 5/3 the one exceptional case is
w'=7. Otherwise b>2(9/8). -/
theorem late_permutation_jump (w w' b : Nat)
    (hj : 5*4 < 3*w) (hm : w ≤ w') (hb : b+5 = w') :
    (w = 7 ∧ w' = 7 ∧ b = 2) ∨ (8 ≤ w' ∧ 2*9 < 8*b) := by
  omega

/-- For the Hilbert 90 calculation, av and bv are the valuations of a
and bπ. The high quotient forces the constant term to dominate. -/
theorem hilbert_depth (j k av bv v : Int) (hk : 0 ≤ k)
    (hv : v = min av bv) (hg : j+k+1 ≤ j+bv-v) :
    v = av ∧ av < bv ∧ k+1 ≤ bv-av := by
  omega

/-- The quadratic Herbrand function, also for jumps before j. -/
def psi (j a : Nat) : Nat := if a ≤ j then a else 2*a-j

/-- The inverse bound on the quotient and the next norm pullback. -/
theorem quadratic_tower (j a : Nat) (ha : psi j a ≤ 2*j) :
    a ≤ (3*j)/2 ∧ psi j (j+a) ≤ 4*j ∧ psi j (j+(3*j)/2) ≤ 4*j := by
  unfold psi at *
  split at ha <;> constructor
  all_goals first | omega | (constructor <;> split <;> omega)

/-- An excessively deep character would have to come from a line of
integral break a. This fails since e w is never divisible by four. -/
theorem integral_obstruction (e w a : Nat) (he : e = 3 ∨ e = 5) (sw : slopes w) :
    e*w ≠ 4*a := by
  unfold slopes at sw
  rcases he with h | h <;> subst e <;> omega

theorem jump_window (e w b j : Nat) (he : e = 3 ∨ e = 5) (sw : slopes w)
    (line : b+3*j = e*w) (lower : 2*j ≤ b)
    (pullback : 4*j < b → ∃ a : Nat, b+3*j = 4*a) :
    b ≤ 4*j ∧ 5*j ≤ e*w ∧ e*w ≤ 7*j := by
  have upper : b ≤ 4*j := by
    by_cases h : 4*j < b
    · obtain ⟨a, ha⟩ := pullback h
      exact (integral_obstruction e w a he sw (line.symm.trans ha)).elim
    · omega
  omega

def survives (e w j : Nat) : Prop :=
  j < 2*e ∧ j % 2 = 1 ∧ j % e ≠ 0 ∧ 5*j ≤ e*w ∧ e*w ≤ 7*j

def inTable (e w j : Nat) : Prop :=
  (e = 3 ∧ w = 9 ∧ j = 5) ∨
  (e = 5 ∧ w = 7 ∧ j = 7) ∨
  (e = 5 ∧ w = 9 ∧ (j = 7 ∨ j = 9))

theorem exact_table (e w j : Nat) (he : e = 3 ∨ e = 5) (sw : slopes w) :
    survives e w j ↔ inTable e w j := by
  unfold survives inTable
  unfold slopes at sw
  have h5 : j = 5 → j % 5 = 0 := by intro h; subst j; decide
  have h7 : j = 7 → j % 5 ≠ 0 := by intro h; subst j; decide
  have h9 : j = 9 → j % 5 ≠ 0 := by intro h; subst j; decide
  rcases he with h | h <;> subst e <;> omega

/-- A twist increasing the slope preserves the strict comparison. -/
theorem strict_twist (e w w' j b b' : Nat)
    (he : e = 3 ∨ e = 5) (sw : slopes w) (hj : survives e w j)
    (hb : b+3*j = e*w) (hm : w ≤ w') (hb' : b'+3*j = e*w') :
    9*e < 8*j ∧ 2*j ≤ b ∧ b ≤ b' ∧ 2*9*e < 8*b' := by
  have hh := (exact_table e w j he sw).mp hj
  unfold inTable at hh
  rcases he with h | h <;> subst e <;> omega

theorem two_distinct_jumps (i j : Nat)
    (hi : i < 6) (ho : i % 2 = 1) (ht : i % 3 ≠ 0)
    (hj : j < 6) (hu : j % 2 = 1) (hv : j % 3 ≠ 0) (hlt : i < j) :
    i = 1 ∧ j = 5 ∧ i+2*(j-i) = 9 := by
  have := tame_cubic_jumps i hi ho ht
  have := tame_cubic_jumps j hj hu hv
  omega

/-- At upper jumps 1,5 the last lower jump is 9. Thus the inducing
break is at most 16, below twice the last lower jump. -/
theorem two_jump_contradiction (w b : Nat) (sw : slopes w) (ht : 4*5 < 3*w)
    (hb : b = 9+(3*w-4*5)) : b ≤ 16 ∧ b < 2*9 := by
  unfold slopes at sw
  omega

end BinaryLL.Breaks
