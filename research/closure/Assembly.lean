import Std

/-!
Rank eight and Swan six. We use integer exponents in 192nds of a turn,
as in the centered records. The local inputs are the two identities
for the normalized cubics, the real quartic ratio at full Swan, and
the evaluations of the normalized records. We keep all probes labeled.
-/

namespace Assembly

abbrev Probe := Fin 4

/-- Data seen by the seven tests. The line and first cubic are normalized.
The first two quartics are the real endpoint probes. -/
structure Record where
  w : Int
  line : Int
  cubic : Int
  sw : Probe → Int
  phase : Probe → Int

def upper (x : Record) : Int := x.line / 48 % 2
def full (x : Record) : Int := if x.sw 0 = 24 then 1 else 0

/-- The two local identities of Six, in additive exponents. -/
structure LocalLaws (x : Record) (a : Int) : Prop where
  bit : a = 0 ∨ a = 1
  square : 2*x.cubic % 192 = 96*((upper x + full x + a*(1 + full x)) % 2)
  ratio : full x = 1 → (x.phase 1 - x.phase 0) % 192 = 96*((upper x + a) % 2)

def alpha (x : Record) : Int :=
  (upper x + (if full x = 1 then x.phase 1 - x.phase 0 else 2*x.cubic) / 96) % 2

theorem recovery (x : Record) (a : Int) (h : LocalLaws x a) : alpha x = a := by
  have ha := h.bit
  have hs := h.square
  have hc : full x = 0 ∨ full x = 1 := by unfold full; split <;> simp
  unfold alpha
  rcases hc with hc | hc
  · rw [hc] at hs
    rw [if_neg (show full x ≠ 1 by omega)]
    simp only [Int.add_zero, Int.mul_one] at hs
    omega
  · have hr := h.ratio hc
    rw [if_pos hc]
    omega

/-- Both omitted ordinary phases follow from the same output bit. -/
def omitted (x : Record) : Int × Int :=
  ((2*x.w + 96*alpha x) % 192,
   (3*x.w + x.cubic + 96*(alpha x + full x)) % 192)

theorem recoverBoth (x : Record) (a qminus : Int) (h : LocalLaws x a)
    (hminus : (x.cubic - qminus) % 192 = 96*((a + full x) % 2)) :
    omitted x = ((2*x.w + 96*a) % 192, (3*x.w + qminus) % 192) := by
  unfold omitted
  rw [recovery x a h]
  congr 1
  omega

/- Differences of standard and quartic exponents are written w and p.
For even Swan the record divides by a standard power. At the first
odd probe it squares the phase before dividing. At every other odd
probe it keeps the ratio to that same first odd phase. -/
def EvenRule (w s p : Int) : Prop :=
  (s = 18 ∧ (p - 3*w) % 192 = 0) ∨
  (s = 20 ∧ (p - 2*w) % 192 = 0) ∨
  (s = 22 ∧ (p - w) % 192 = 0) ∨
  (s = 24 ∧ p % 192 = 0)

def OddRule (w s p : Int) : Prop :=
  (s = 19 ∧ (2*p - w) % 192 = 0) ∨
  (s = 21 ∧ (2*p - 3*w) % 192 = 0) ∨
  (s = 23 ∧ (2*p - w) % 192 = 0)

def Certificate (w : Int) (s p : Probe → Int) : Prop :=
  (4*w) % 192 = 0 ∧
  ((∀ i, EvenRule w (s i) (p i)) ∨
   ∃ j, OddRule w (s j) (p j) ∧
     ∀ i, EvenRule w (s i) (p i) ∨ (s i = s j ∧ (p i - p j) % 192 = 0))

/-- A centered twist by the t-th power of a primitive eighth root.
The standard Swan is six. Each pair uses its own conductor. -/
def Shift (w : Int) (s p : Probe → Int) (t : Int) : Prop :=
  (w - 144*t) % 192 = 0 ∧ ∀ i, (p i - 24*s i*t) % 192 = 0

theorem evenShift (w s p t : Int) (h : EvenRule w s p)
    (hw : (w - 144*t) % 192 = 0) : (p - 24*s*t) % 192 = 0 := by
  rcases h with ⟨rfl,h⟩ | ⟨rfl,h⟩ | ⟨rfl,h⟩ | ⟨rfl,h⟩ <;> omega

theorem oddChoice (w s p t : Int) (h : OddRule w s p)
    (hw : (w - 144*t) % 192 = 0) :
    (p - 24*s*t) % 192 = 0 ∨ (p - 24*s*(t+4)) % 192 = 0 := by
  rcases h with ⟨rfl,h⟩ | ⟨rfl,h⟩ | ⟨rfl,h⟩ <;> omega

theorem jointLift (w : Int) (s p : Probe → Int) (h : Certificate w s p) :
    ∃ t : Int, Shift w s p t := by
  obtain ⟨h4, rows⟩ := h
  let t := 3*(w/48)
  have hw : (w - 144*t) % 192 = 0 := by unfold t; omega
  rcases rows with he | ⟨j, ho, hrest⟩
  · exact ⟨t, hw, fun i => evenShift _ _ _ _ (he i) hw⟩
  have complete (u : Int) (hu : (w - 144*u) % 192 = 0)
      (hj : (p j - 24*s j*u) % 192 = 0) : Shift w s p u := by
    refine ⟨hu, ?_⟩
    intro i
    rcases hrest i with hi | ⟨hs,hr⟩
    · exact evenShift _ _ _ _ hi hu
    · rw [hs]
      omega
  rcases oddChoice w (s j) (p j) t ho hw with hj | hj
  · exact ⟨t, complete t hw hj⟩
  · exact ⟨t+4, complete (t+4) (by omega) hj⟩


/-- Discarding the phases leaves the conductor condition. Thus all odd
entries have one and the same Swan, as in the recorded patterns. -/
def Shape (s : Probe → Int) : Prop := Certificate 0 s (fun _ => 0)

theorem shapeOf (w : Int) (s p : Probe → Int) (h : Certificate w s p) : Shape s := by
  have even (i : Probe) (hi : EvenRule w (s i) (p i)) : EvenRule 0 (s i) 0 := by
    unfold EvenRule at *
    omega
  refine ⟨by decide, ?_⟩
  rcases h.2 with he | ⟨j, hj, rest⟩
  · exact Or.inl fun i => even i (he i)
  refine Or.inr ⟨j, ?_, ?_⟩
  · change OddRule 0 (s j) 0
    unfold OddRule at *
    omega
  · intro i
    rcases rest i with hi | ⟨hi,_⟩
    · exact Or.inl (even i hi)
    · exact Or.inr ⟨hi, rfl⟩

/-- Necessity of the same normalized comparisons. No assumption about
phase branches is used. -/
theorem invariance (w : Int) (s p : Probe → Int) (t : Int)
    (shape : Shape s) (h : Shift w s p t) : Certificate w s p := by
  obtain ⟨hw,hp⟩ := h
  have even (i : Probe) (hi : EvenRule 0 (s i) 0) : EvenRule w (s i) (p i) := by
    have hs := hp i
    unfold EvenRule
    rcases hi with ⟨hr,_⟩ | ⟨hr,_⟩ | ⟨hr,_⟩ | ⟨hr,_⟩ <;>
      rw [hr] at hs ⊢ <;> omega
  refine ⟨by omega, ?_⟩
  rcases shape.2 with he | ⟨j,hj,rest⟩
  · exact Or.inl fun i => even i (he i)
  have hs := hp j
  refine Or.inr ⟨j, ?_, ?_⟩
  · unfold OddRule
    rcases hj with ⟨hr,_⟩ | ⟨hr,_⟩ | ⟨hr,_⟩ <;> rw [hr] at hs ⊢ <;> omega
  · intro i
    rcases rest i with hi | ⟨hi,_⟩
    · exact Or.inl (even i hi)
    have hu := hp i
    rw [hi] at hu
    exact Or.inr ⟨hi, by omega⟩

theorem orbitCriterion (w : Int) (s p : Probe → Int) (shape : Shape s) :
    Certificate w s p ↔ ∃ t, Shift w s p t :=
  ⟨jointLift w s p, fun ⟨t,h⟩ => invariance w s p t shape h⟩

def period (s : Probe → Int) : Int := if ∀ i, s i % 2 = 0 then 4 else 8

theorem stabilizer (s : Probe → Int) (shape : Shape s) (t : Int) :
    Shift 0 s (fun _ => 0) t ↔ t % period s = 0 := by
  have even (i : Probe) (hi : EvenRule 0 (s i) 0)
      (ht : t % 4 = 0) : (0 - 24*s i*t) % 192 = 0 := by
    rcases hi with ⟨hr,_⟩ | ⟨hr,_⟩ | ⟨hr,_⟩ | ⟨hr,_⟩ <;> rw [hr] <;> omega
  unfold period
  rcases shape.2 with he | ⟨j,hj,rest⟩
  · have ha (i : Probe) : s i % 2 = 0 := by
      have hi := he i
      unfold EvenRule at hi
      omega
    rw [if_pos ha]
    constructor
    · rintro ⟨hw,_⟩
      omega
    · exact fun ht => ⟨by omega, fun i => even i (he i) ht⟩
  · have ha : ¬∀ i, s i % 2 = 0 := by
      intro ht
      have := ht j
      unfold OddRule at hj
      omega
    rw [if_neg ha]
    constructor
    · intro ht
      have hs : (0 - 24*s j*t) % 192 = 0 := ht.2 j
      rcases hj with ⟨hr,_⟩ | ⟨hr,_⟩ | ⟨hr,_⟩ <;> rw [hr] at hs <;> omega
    · intro ht
      refine ⟨by omega, ?_⟩
      intro i
      rcases rest i with hi | ⟨hi,_⟩
      · exact even i hi (by omega)
      · change (0 - 24*s i*t) % 192 = 0
        rw [hi]
        rcases hj with ⟨hr,_⟩ | ⟨hr,_⟩ | ⟨hr,_⟩ <;> rw [hr] <;> omega

theorem shiftsDiffer (w : Int) (s p : Probe → Int) (shape : Shape s) (u t : Int)
    (hu : Shift w s p u) : Shift w s p t ↔ (t-u) % period s = 0 := by
  rw [← stabilizer s shape]
  obtain ⟨hw,hp⟩ := hu
  constructor
  · rintro ⟨ht,htp⟩
    refine ⟨by omega, ?_⟩
    intro i
    change (0 - 24*s i*(t-u)) % 192 = 0
    have h₁ := hp i
    have h₂ := htp i
    rw [Int.mul_sub]
    omega
  · rintro ⟨ht,htp⟩
    refine ⟨by omega, ?_⟩
    intro i
    have h₁ := hp i
    have h₂ : (0 - 24*s i*(t-u)) % 192 = 0 := htp i
    rw [Int.mul_sub] at h₂
    omega

/-- Every compatible tuple gives precisely one centered shift in the
appropriate range, with no independently chosen quartic signs. -/
theorem uniqueLift (w : Int) (s p : Probe → Int) (h : Certificate w s p) :
    ∃ t : Int, (0 ≤ t ∧ t < period s ∧ Shift w s p t) ∧
      ∀ u, 0 ≤ u → u < period s → Shift w s p u → u = t := by
  obtain ⟨v,hv⟩ := jointLift w s p h
  have hs := shapeOf w s p h
  have hp : period s = 4 ∨ period s = 8 := by unfold period; split <;> simp
  have step := shiftsDiffer w s p hs v
  refine ⟨v % period s, ⟨?_, ?_, ?_⟩, ?_⟩
  · rcases hp with h | h <;> rw [h] <;> omega
  · rcases hp with h | h <;> rw [h] <;> omega
  · rw [step _ hv]
    rcases hp with h | h <;> rw [h] <;> omega
  · intro u hu hv' hh
    rw [step _ hv] at hh
    rcases hp with h | h <;> rw [h] at hv' hh ⊢ <;> omega


/-- The measured line and cubic are stored in normalized form. -/
structure Same (x y : Record) : Prop where
  line : x.line = y.line
  cubic : x.cubic = y.cubic
  sw : x.sw = y.sw
  standard : x.w % 192 = y.w % 192
  probes : ∀ i, x.phase i % 192 = y.phase i % 192

def Reduced (x y : Record) : Prop :=
  x.line = y.line ∧ x.cubic = y.cubic ∧ x.sw = y.sw ∧
  Certificate (x.w - y.w) x.sw (fun i => x.phase i - y.phase i)

def Translates (t : Int) (x y : Record) : Prop :=
  x.line = y.line ∧ x.cubic = y.cubic ∧ x.sw = y.sw ∧
  Shift (y.w - x.w) x.sw (fun i => y.phase i - x.phase i) t

theorem sameSymm {x y : Record} (h : Same x y) : Same y x :=
  ⟨h.line.symm, h.cubic.symm, h.sw.symm, h.standard.symm, fun i => (h.probes i).symm⟩

theorem sameTrans {x y z : Record} (h : Same x y) (g : Same y z) : Same x z :=
  ⟨h.line.trans g.line, h.cubic.trans g.cubic, h.sw.trans g.sw, h.standard.trans g.standard,
    fun i => (h.probes i).trans (g.probes i)⟩

theorem sameOmitted {x y : Record} (h : Same x y) : omitted x = omitted y := by
  have hf : full x = full y := by unfold full; rw [h.sw]
  have hb : upper x = upper y := by unfold upper; rw [h.line]
  have hp := h.probes 0
  have hq := h.probes 1
  have ha : alpha x = alpha y := by
    unfold alpha
    rw [hb, hf, h.cubic]
    split <;> omega
  have hw := h.standard
  unfold omitted
  rw [ha, hf, h.cubic]
  congr 1 <;> omega

theorem sameTranslate {x y x' y' : Record} (t : Int) (h : Same x y)
    (hx : Translates t x x') (hy : Translates t y y') : Same x' y' := by
  obtain ⟨lx,cx,sx,wx,px⟩ := hx
  obtain ⟨ly,cy,sy,wy,py⟩ := hy
  refine ⟨lx.symm.trans (h.line.trans ly), cx.symm.trans (h.cubic.trans cy),
    sx.symm.trans (h.sw.trans sy), ?_, ?_⟩
  · have := h.standard
    omega
  · intro i
    have h₁ : (x'.phase i - x.phase i - 24*x.sw i*t) % 192 = 0 := px i
    have h₂ : (y'.phase i - y.phase i - 24*y.sw i*t) % 192 = 0 := py i
    rw [h.sw] at h₁
    have := h.probes i
    omega

/-- Equality of normalized records is an orbit condition in either direction. -/
theorem reducedSymm {x y : Record} (h : Reduced x y) : Reduced y x := by
  obtain ⟨hl,hc,hs,cert⟩ := h
  refine ⟨hl.symm,hc.symm,hs.symm,?_⟩
  rw [← hs]
  obtain ⟨t,hw,hp⟩ := jointLift _ _ _ cert
  apply invariance _ _ _ (-t) (shapeOf _ _ _ cert)
  refine ⟨by omega,?_⟩
  intro i
  have h₁ : (x.phase i - y.phase i - 24*x.sw i*t) % 192 = 0 := hp i
  change (y.phase i - x.phase i - 24*x.sw i*(-t)) % 192 = 0
  rw [Int.mul_neg]
  omega

/-- A space of centered rows, with the given twist laws and separation by the
seven tests. No map to another space or enumeration of lifts is supplied. -/
structure Rows (X : Type) where
  read : X → Record
  twist : Int → X → X
  law : ∀ t x, Translates t (read x) (read (twist t x))
  separate : ∀ x y, Same (read x) (read y) → x = y

theorem attain {Y : Type} (B : Rows Y) (x : Record) (y : Y)
    (h : Reduced x (B.read y)) : ∃ y', Same x (B.read y') := by
  obtain ⟨hl,hc,hs,cert⟩ := h
  obtain ⟨t,hw,hp⟩ := jointLift _ _ _ cert
  obtain ⟨ly,cy,sy,wy,py⟩ := B.law t y
  refine ⟨B.twist t y, hl.trans ly, hc.trans cy, hs.trans sy, ?_, ?_⟩
  · omega
  · intro i
    have h₁ : (x.phase i - (B.read y).phase i - 24*x.sw i*t) % 192 = 0 := hp i
    have h₂ : ((B.read (B.twist t y)).phase i - (B.read y).phase i -
        24*(B.read y).sw i*t) % 192 = 0 := py i
    rw [hs] at h₁
    omega

/-- Equality of the two sets of reduced tuples gives the unique simultaneous
bijection of centered rows. The hypotheses concern orbits, not matches
of individual lifts. -/
theorem matchCentered {X Y : Type} (A : Rows X) (B : Rows Y)
    (forward : ∀ x, ∃ y, Reduced (A.read x) (B.read y))
    (backward : ∀ y, ∃ x, Reduced (A.read x) (B.read y)) :
    ∃ f : X → Y, Function.Injective f ∧ Function.Surjective f ∧
      (∀ x, Same (A.read x) (B.read (f x))) ∧
      (∀ x, omitted (A.read x) = omitted (B.read (f x))) ∧
      (∀ t x, f (A.twist t x) = B.twist t (f x)) ∧
      (∀ g : X → Y, (∀ x, Same (A.read x) (B.read (g x))) → g = f) := by
  have cover (x : X) : ∃ y, Same (A.read x) (B.read y) := by
    obtain ⟨y,hy⟩ := forward x
    exact attain B _ y hy
  let f := fun x => Classical.choose (cover x)
  have hf : ∀ x, Same (A.read x) (B.read (f x)) := fun x => Classical.choose_spec (cover x)
  refine ⟨f,?_,?_,hf,fun x => sameOmitted (hf x),?_,?_⟩
  · intro x z he
    have hx := hf x
    rw [he] at hx
    exact A.separate x z (sameTrans hx (sameSymm (hf z)))
  · intro y
    obtain ⟨x,hx⟩ := backward y
    obtain ⟨z,hz⟩ := attain A _ x (reducedSymm hx)
    exact ⟨z,B.separate _ _ (sameSymm (sameTrans hz (hf z)))⟩
  · intro t x
    exact B.separate _ _ (sameTrans (sameSymm (hf _))
      (sameTranslate t (hf x) (A.law t x) (B.law t (f x))))
  · intro g hg
    funext x
    exact B.separate _ _ (sameTrans (sameSymm (hg x)) (hf x))

/-- Multiplicities of the seven conductor patterns, followed by the contribution
of the lower layers with the three old Swan-four families removed. -/
theorem counts :
    (48+12+6+4) * 4 + (16+8+4) * 8 = 504 ∧
    (48+12+6+4) + (16+8+4) = 98 ∧
    (3+6+45) + (1+3+9) + 6 = 73 ∧
    9135+5+16 = 9156 ∧ 9156+(73-3)+98 = 9324 := by decide


theorem sameReduced {x y : Record} (hs : Shape x.sw) (h : Same x y) : Reduced x y := by
  refine ⟨h.line,h.cubic,h.sw,invariance _ _ _ 0 hs ?_⟩
  refine ⟨?_,?_⟩
  · have := h.standard
    omega
  · intro i
    change (x.phase i - y.phase i - 24*x.sw i*0) % 192 = 0
    rw [Int.mul_zero]
    have := h.probes i
    omega

/-- To check separation of all centered lifts it is enough to separate
the normalized families and know that the predicted period fixes a row.
The converse stabilizer inclusion follows from the measured phases. -/
theorem separateLifts {X : Type} (read : X → Record) (twist : Int → X → X)
    (law : ∀ t x, Translates t (read x) (read (twist t x)))
    (shape : ∀ x, Shape (read x).sw)
    (families : ∀ x y, Reduced (read x) (read y) → ∃ t, twist t x = y)
    (fixes : ∀ t x, t % period (read x).sw = 0 → twist t x = x) :
    ∀ x y, Same (read x) (read y) → x = y := by
  intro x y he
  obtain ⟨t,ht⟩ := families x y (sameReduced (shape x) he)
  obtain ⟨_,_,_,hw,hp⟩ := law t x
  rw [ht] at hw hp
  have per : t % period (read x).sw = 0 := by
    apply (stabilizer _ (shape x) t).mp
    refine ⟨?_,?_⟩
    · have := he.standard
      omega
    · intro i
      have h₁ := he.probes i
      have h₂ : ((read y).phase i - (read x).phase i - 24*(read x).sw i*t) % 192 = 0 :=
        hp i
      change (0 - 24*(read x).sw i*t) % 192 = 0
      omega
  exact (fixes t x per).symm.trans ht

/- The unramified parameter g acts on a centered row x by put g x.
The relation overlap g h t specifies that g/h is the t-th power of
the chosen eighth root. The same composition and relation are used
on both sides. Infinite rows and parameter types are allowed. -/
structure Extension {X : Type} (A : Rows X) (G R : Type)
    (mul : G → G → G) (overlap : G → G → Int → Prop) where
  put : G → X → R
  act : G → R → R
  cover : ∀ r, ∃ g x, put g x = r
  compose : ∀ h g x, act h (put g x) = put (mul h g) x
  fibers : ∀ g h x z, put g x = put h z ↔ ∃ t, overlap g h t ∧ A.twist t x = z

section Descent

variable {X Y G R S : Type} {A : Rows X} {B : Rows Y}
variable {mul : G → G → G} {overlap : G → G → Int → Prop}
variable (E : Extension A G R mul overlap) (F : Extension B G S mul overlap)

theorem commonFibers (f : X → Y) (inj : Function.Injective f)
    (eqv : ∀ t x, f (A.twist t x) = B.twist t (f x)) (g h : G) (x z : X) :
    E.put g x = E.put h z ↔ F.put g (f x) = F.put h (f z) := by
  rw [E.fibers, F.fibers]
  constructor
  · rintro ⟨t,ho,ht⟩
    exact ⟨t,ho,(eqv t x).symm.trans (congrArg f ht)⟩
  · rintro ⟨t,ho,ht⟩
    exact ⟨t,ho,inj ((eqv t x).trans ht)⟩

/-- The centered comparison descends to arbitrary unramified twists,
without choosing a compatible system of eighth roots. -/
theorem matchFull
    (forward : ∀ x, ∃ y, Reduced (A.read x) (B.read y))
    (backward : ∀ y, ∃ x, Reduced (A.read x) (B.read y))
    (P : R → S → Prop)
    (localInput : ∀ g x y, Same (A.read x) (B.read y) →
      omitted (A.read x) = omitted (B.read y) → P (E.put g x) (F.put g y)) :
    ∃ φ : R → S, Function.Injective φ ∧ Function.Surjective φ ∧
      (∀ r, P r (φ r)) ∧ (∀ g r, φ (E.act g r) = F.act g (φ r)) := by
  obtain ⟨f,inj,onto,hf,hout,eqv,_⟩ := matchCentered A B forward backward
  have fibers := commonFibers E F f inj eqv
  let g := fun r => Classical.choose (E.cover r)
  have rest (r : R) : ∃ x, E.put (g r) x = r := Classical.choose_spec (E.cover r)
  let x := fun r => Classical.choose (rest r)
  have hx (r : R) : E.put (g r) (x r) = r := Classical.choose_spec (rest r)
  let φ := fun r => F.put (g r) (f (x r))
  have desc (k : G) (z : X) : φ (E.put k z) = F.put k (f z) :=
    (fibers _ _ _ _).mp (hx _)
  refine ⟨φ,?_,?_,?_,?_⟩
  · intro r s h
    exact (hx r).symm.trans (((fibers _ _ _ _).mpr h).trans (hx s))
  · intro s
    obtain ⟨k,y,rfl⟩ := F.cover s
    obtain ⟨z,rfl⟩ := onto y
    exact ⟨E.put k z,desc k z⟩
  · intro r
    obtain ⟨k,z,rfl⟩ := E.cover r
    rw [desc]
    exact localInput k z (f z) (hf z) (hout z)
  · intro a r
    obtain ⟨k,z,rfl⟩ := E.cover r
    rw [E.compose, desc, desc, F.compose]
end Descent

#print axioms recovery
#print axioms recoverBoth
#print axioms evenShift
#print axioms oddChoice
#print axioms jointLift
#print axioms shapeOf
#print axioms invariance
#print axioms orbitCriterion
#print axioms stabilizer
#print axioms shiftsDiffer
#print axioms uniqueLift
#print axioms sameSymm
#print axioms sameTrans
#print axioms sameOmitted
#print axioms sameTranslate
#print axioms reducedSymm
#print axioms attain
#print axioms matchCentered
#print axioms counts
#print axioms sameReduced
#print axioms separateLifts
#print axioms commonFibers
#print axioms matchFull

end Assembly
