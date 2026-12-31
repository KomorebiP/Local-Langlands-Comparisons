import Std

/-!
# UAI5. Reconstruction of the regular binary boundary polynomial

A word records coefficients in increasing degree. Only indices through its
specified degree are meaningful. The relation 'rows' consists of regular
matched rows, with the rank divided by h. Its two words may initially differ.

The main result 'reconstruct' proves the degree induction for the regular
rows in Reverse.md. The comparison and character inputs are explicit in
'Inputs'. In particular it does not assume that the degree-two reverse
probes agree, or that the observed words already agree on either end.
It proves the quartic calibration using multiplication by 1 + T in the
binary group truncated at degree two. Local representation theory, the
nonregular reduction, and generation by irreducibles in degrees 2s for
s ≥ 3 are outside this theorem.
-/

namespace UAI5

abbrev Word := Nat → Bool
abbrev Rows := Nat → Word → Word → Prop

def Agree (m : Nat) (p q : Word) : Prop :=
  ∀ i, i ≤ m → p i = q i

def Known (rows : Rows) (d : Nat) : Prop :=
  ∀ p q, rows d p q → Agree d p q

def rev (d : Nat) (p : Word) : Word := fun i => p (d - i)

def parity (p : Word) : Nat → Bool
  | 0 => p 0
  | n + 1 => Bool.xor (parity p n) (p (n + 1))

/-- Irreducibility is used through these elementary necessary conditions.
An irreducible over F₂ cannot have only even powers, since it would be a
square. For d > 1 its value at 1 is nonzero. -/
structure Regular (d : Nat) (p : Word) : Prop where
  first : p 0 = true
  last : p d = true
  atOne : 1 < d → parity p d = true
  oddCoeff : ∃ i, i ≤ d ∧ i % 2 = 1 ∧ p i = true

theorem parity_congr {m : Nat} {p q : Word} (e : Agree m p q) :
    parity p m = parity q m := by
  induction m with
  | zero => exact e 0 (by omega)
  | succ m ih =>
    rw [parity, parity, ih (fun i hi => e i (by omega)), e (m+1) (by omega)]

private theorem xor_left {x y z : Bool} (e : Bool.xor x y = Bool.xor x z) :
    y = z := by
  cases x <;> cases y <;> cases z <;> simp_all

private theorem xor_right {x y z : Bool} (e : Bool.xor x z = Bool.xor y z) :
    x = y := by
  cases x <;> cases y <;> cases z <;> simp_all

/-- Equal parity recovers any one missing coefficient. -/
theorem parity_fill {m c : Nat} {p q : Word}
    (eqParity : parity p m = parity q m)
    (others : ∀ i, i ≤ m → i ≠ c → p i = q i) :
    Agree m p q := by
  induction m with
  | zero =>
    intro i hi
    have : i = 0 := by omega
    subst i
    exact eqParity
  | succ m ih =>
    rw [parity, parity] at eqParity
    by_cases last : m+1 = c
    · have low : Agree m p q := fun i hi => others i (by omega) (by omega)
      rw [parity_congr low] at eqParity
      intro i hi
      by_cases endpt : i = m+1
      · subst i
        exact xor_left eqParity
      · exact low i (by omega)
    · have hl := others (m+1) (by omega) last
      rw [hl] at eqParity
      have low := ih (xor_right eqParity) (fun i hi => others i (by omega))
      intro i hi
      by_cases endpt : i = m+1
      · subst i
        exact hl
      · exact low i (by omega)

/-- Both truncations together with parity suffice, including even degrees. -/
theorem both_ends {d : Nat} {p q : Word} (hd : 1 < d)
    (rp : Regular d p) (rq : Regular d q)
    (front : Agree ((d-1)/2) p q)
    (back : Agree ((d-1)/2) (rev d p) (rev d q)) :
    Agree d p q := by
  apply parity_fill (c := d/2) ((rp.atOne hd).trans (rq.atOne hd).symm)
  intro i hi hne
  by_cases left : i ≤ (d-1)/2
  · exact front i left
  · have eq := back (d-i) (by omega)
    unfold rev at eq
    rwa [show d-(d-i) = i by omega] at eq

private theorem small_degree {d : Nat} {p q : Word} (hd : 0 < d) (small : d ≤ 3)
    (rp : Regular d p) (rq : Regular d q) (front : Agree ((d-1)/2) p q) :
    Agree d p q := by
  by_cases one : d = 1
  · intro i hi
    by_cases last : i = d
    · subst i
      exact rp.last.trans rq.last.symm
    · exact front i (by omega)
  · have big : 1 < d := by omega
    apply parity_fill (c := d-1) ((rp.atOne big).trans (rq.atOne big).symm)
    intro i hi hne
    by_cases last : i = d
    · subst i
      exact rp.last.trans rq.last.symm
    · exact front i (by omega)

abbrev Bits := Bool × Bool

def lowTwo (p : Word) : Bits := (p 1, p 2)

/-- Multiplication by 1+T modulo T³ on (a,b) representing 1+aT+bT². -/
def step (x : Bits) : Bits := (!x.1, Bool.xor x.2 x.1)

def gen : Bits := (true, false)

/-- The first digit zero forces the reciprocal of a regular quartic
to reduce to the generator of G₂. -/
theorem quartic {p : Word} (reg : Regular 4 p) (first : p 1 = false) :
    lowTwo (rev 4 p) = gen := by
  obtain ⟨i, hi, odd, val⟩ := reg.oddCoeff
  have third : p 3 = true := by
    have : i = 1 ∨ i = 3 := by omega
    rcases this with rfl | rfl
    · simp [first] at val
    · exact val
  have par := reg.atOne (by omega)
  have second : p 2 = false := by
    cases h : p 2
    · rfl
    · simp [parity, reg.first, reg.last, first, third, h] at par
  change (p 3, p 2) = (true, false)
  rw [third, second]

variable {C : Type} [Mul C]

/-- Only the character law along the generator and nontriviality on
1+T² are needed. No algebraic laws on the target are assumed. -/
structure Probe₂ (C : Type) [Mul C] where
  val : Bits → C
  timesGen : ∀ x, val (step x) = val x * val gen
  primitive : val (false, true) ≠ val (false, false)

theorem Probe₂.calibrate (u v : Probe₂ C) (h : u.val gen = v.val gen) :
    ∀ x, u.val x = v.val x := by
  have next : ∀ x, u.val x = v.val x → u.val (step x) = v.val (step x) := by
    intro x e
    rw [u.timesGen, v.timesGen, e, h]
  have a := next gen h
  have b := next _ a
  have c := next _ b
  rintro ⟨i,j⟩
  cases i <;> cases j
  · exact c
  · exact a
  · exact h
  · exact b

theorem Probe₂.faithful (u : Probe₂ C) {x y : Bits} (h : u.val x = u.val y) :
    x = y := by
  have next : ∀ x y, u.val x = u.val y → u.val (step x) = u.val (step y) := by
    intro a b e
    rw [u.timesGen, u.timesGen, e]
  have a := next _ _ h
  have b := next _ _ a
  have c := next _ _ b
  have ne := u.primitive
  obtain ⟨i,j⟩ := x
  obtain ⟨k,l⟩ := y
  cases i <;> cases j <;> cases k <;> cases l <;>
    simp only [step, Bool.xor, Bool.not_true, Bool.not_false] at * <;> grind

/-- At equal lower digits a primitive character detects digit j.
All uses are on normalized words. -/
structure Probe (C : Type) (j : Nat) where
  val : Word → C
  trunc : ∀ {p q}, Agree j p q → val p = val q
  separates : ∀ {p q}, p 0 = true → q 0 = true → Agree (j-1) p q →
    val p = val q → p j = q j

omit [Mul C] in
theorem read_digits {p q : Word} {start m : Nat} (probes : ∀ j, Probe C j)
    (hp : p 0 = true) (hq : q 0 = true) (base : Agree start p q)
    (values : ∀ j, start < j → j ≤ m → (probes j).val p = (probes j).val q) :
    Agree m p q := by
  intro i hi
  induction i using Nat.strongRecOn with
  | ind i ih =>
    by_cases small : i ≤ start
    · exact base i small
    · exact (probes i).separates hp hq (fun k hk => ih k (by omega) (by omega))
        (values i (by omega) hi)

/-- The half-rank condition for a forward test of rank hj+1. -/
theorem front_room {h j d : Nat} (hh : 2 ≤ h) (hj : 2*j < d) :
    2*(h*j+1) ≤ h*d := by
  have a := Nat.mul_le_mul_left h (show 2*j+1 ≤ d by omega)
  rw [Nat.mul_add, Nat.mul_one, Nat.mul_left_comm h 2 j] at a
  omega

/-- A reverse test of rank hj−1 also fits at the calibrating degree 2j. -/
theorem back_room {h j d : Nat} (hj : 2*j ≤ d) : 2*(h*j-1) ≤ h*d := by
  have a := Nat.mul_le_mul_left h hj
  rw [Nat.mul_left_comm h 2 j] at a
  omega

/-- External inputs, restricted to the regular rows through degree D.

* 'frontPair', 'twoPair', 'backPair' express the two local evaluation
  formulas and the supplied half-rank comparisons in the admissible range.
* 'frontLabels' is the forward label lemma from Binary §3.
* 'backGenerators' is the character-separation consequence of generation
  by regular degree-2j reciprocal polynomials. It is only needed for j ≥ 3.
* 'anchor' supplies the single regular quartic whose first digit vanishes.
  It places no constraint on its partner beyond membership in 'rows'.
-/
structure Inputs (C : Type) [Mul C] (h D : Nat) (rows : Rows) where
  regular : ∀ {d p q}, 0 < d → d ≤ D → rows d p q → Regular d p ∧ Regular d q
  anchor : 4 ≤ D → ∃ p q, rows 4 p q ∧ p 1 = false
  frontL : ∀ j, Probe C j
  frontR : ∀ j, Probe C j
  twoL : Probe₂ C
  twoR : Probe₂ C
  backL : ∀ j, Probe C j
  backR : ∀ j, Probe C j
  frontPair : ∀ {d j p q}, 0 < j → d ≤ D → 2*(h*j+1) ≤ h*d → rows d p q →
    (frontL j).val p = (frontR j).val q
  twoPair : ∀ {d p q}, d ≤ D → 2*(h*2-1) ≤ h*d → rows d p q →
    twoL.val (lowTwo (rev d p)) = twoR.val (lowTwo (rev d q))
  backPair : ∀ {d j p q}, 3 ≤ j → d ≤ D → 2*(h*j-1) ≤ h*d → rows d p q →
    (backL j).val (rev d p) = (backR j).val (rev d q)
  frontLabels : ∀ {j}, 0 < j → 2*j < D →
    (∀ e, 0 < e → 2*e ≤ j → Known rows e) →
    ∀ q, q 0 = true → (frontL j).val q = (frontR j).val q
  backGenerators : ∀ {j}, 3 ≤ j → 2*j < D →
    (∀ p q, rows (2*j) p q →
      (backL j).val (rev (2*j) p) = (backR j).val (rev (2*j) p)) →
    ∀ x, x 0 = true → (backL j).val x = (backR j).val x

variable {h D : Nat} {rows : Rows} (S : Inputs C h D rows)

include S

theorem read_front (hh : 2 ≤ h) {d p q} (pos : 0 < d) (bound : d ≤ D)
    (lower : ∀ e, 0 < e → e < d → Known rows e) (row : rows d p q) :
    Agree ((d-1)/2) p q := by
  obtain ⟨rp,rq⟩ := S.regular pos bound row
  have first : Agree 0 p q := by
    intro i hi
    rw [show i = 0 by omega, rp.first, rq.first]
  apply read_digits S.frontL rp.first rq.first first
  intro j hj fit
  have room := front_room (j := j) (d := d) hh (by omega)
  have label := S.frontLabels hj (by omega)
    (fun e he small => lower e he (by omega)) q rq.first
  exact (S.frontPair hj bound room row).trans label.symm

/-- Only the smaller degrees and the forward probe are used before comparing
the two reverse characters at the quartic generator. -/
theorem calibrate_two (hh : 2 ≤ h) (bound : 4 ≤ D)
    (lower : ∀ e, 0 < e → e < 4 → Known rows e) :
    ∀ x, S.twoL.val x = S.twoR.val x := by
  obtain ⟨p,q,row,first⟩ := S.anchor bound
  obtain ⟨rp,rq⟩ := S.regular (by omega) bound row
  have fwd := read_front S hh (by omega) bound lower row
  have other := (fwd 1 (by omega)).symm.trans first
  have pair := S.twoPair bound (back_room (by omega)) row
  rw [quartic rp first, quartic rq other] at pair
  exact Probe₂.calibrate S.twoL S.twoR pair

theorem read_back (hh : 2 ≤ h) {d p q} (big : 4 ≤ d) (bound : d ≤ D)
    (lower : ∀ e, 0 < e → e < d → Known rows e) (row : rows d p q) :
    Agree ((d-1)/2) (rev d p) (rev d q) := by
  obtain ⟨rp,rq⟩ := S.regular (by omega) bound row
  have pf : rev d p 0 = true := by simpa [rev] using rp.last
  have qf : rev d q 0 = true := by simpa [rev] using rq.last
  have two := calibrate_two S hh (by omega) (fun e he lt => lower e he (by omega))
  have pair := S.twoPair bound (back_room (by omega)) row
  rw [← two] at pair
  have bits := S.twoL.faithful pair
  have base : Agree 2 (rev d p) (rev d q) := by
    intro i hi
    have : i = 0 ∨ i = 1 ∨ i = 2 := by omega
    rcases this with rfl | rfl | rfl
    · exact pf.trans qf.symm
    · exact congrArg Prod.fst bits
    · exact congrArg Prod.snd bits
  apply read_digits S.backL pf qf base
  intro j hj fit
  have calibrated : (S.backL j).val (rev d q) = (S.backR j).val (rev d q) := by
    apply S.backGenerators (by omega) (by omega) _ _ qf
    intro u v uv
    have known := lower (2*j) (by omega) (by omega) u v uv
    have cut : Agree j (rev (2*j) v) (rev (2*j) u) :=
      fun i _ => (known (2*j-i) (by omega)).symm
    have eq := S.backPair (j := j) (by omega) (by omega) (back_room (by omega)) uv
    exact eq.trans ((S.backR j).trunc cut)
  exact (S.backPair (j := j) (by omega) bound (back_room (by omega)) row).trans
    calibrated.symm

/-- Conditional binary reconstruction in every positive degree through D. -/
theorem reconstruct (hh : 2 ≤ h) : ∀ d, 0 < d → d ≤ D → Known rows d := by
  intro d
  induction d using Nat.strongRecOn with
  | ind d ih =>
    intro pos bound p q row
    have lower : ∀ e, 0 < e → e < d → Known rows e :=
      fun e he lt => ih e lt he (by omega)
    obtain ⟨rp,rq⟩ := S.regular pos bound row
    have front := read_front S hh pos bound lower row
    by_cases small : d ≤ 3
    · exact small_degree pos small rp rq front
    · exact both_ends (by omega) rp rq front (read_back S hh (by omega) bound lower row)

#print axioms both_ends
#print axioms quartic
#print axioms Probe₂.faithful
#print axioms calibrate_two
#print axioms read_back
#print axioms reconstruct

end UAI5

