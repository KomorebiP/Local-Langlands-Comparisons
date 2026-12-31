import Std

/-!
# Local contact factors

This module proves the multiplicative reduction of the mixed comparison in
geometry/Contact.md. A scalar denotes a nonzero local factor as a function of
its complex argument. The identities are cleared of denominators.

L is the high row. U and B have positive ranks u and b. Write χ = det U
and ρ = det B. The endpoint formulas, equality of the top digit orbits,
and the tame twisting law are local hypotheses. The proofs do not
construct Weil representations or prove the geometric endpoint law.
-/

namespace LocalContact

/-- The multiplicative laws used for nonzero factors. -/
class Factors (C : Type) extends One C, Mul C where
  oneMul : ∀ x : C, 1 * x = x
  assoc : ∀ x y z : C, x * y * z = x * (y * z)
  comm : ∀ x y : C, x * y = y * x
  cancel : ∀ {x y z : C}, x * z = y * z → x = y

variable {C : Type} [Factors C]

instance : Std.Associative (α := C) (· * ·) := ⟨Factors.assoc⟩
instance : Std.Commutative (α := C) (· * ·) := ⟨Factors.comm⟩

def power {A : Type} [One A] [Mul A] (x : A) : Nat → A
  | 0 => 1
  | n+1 => power x n * x

theorem power_succ (x : C) (n : Nat) : power x (n+1) = power x n * x := rfl

theorem power_add (x : C) (n m : Nat) :
    power x (n+m) = power x n * power x m := by
  induction m with
  | zero =>
    rw [Nat.add_zero, power, Factors.comm, Factors.oneMul]
  | succ m ih =>
    rw [← Nat.add_assoc, power, ih, power_succ x m, Factors.assoc]

theorem power_mul (x : C) (n m : Nat) :
    power x (n*m) = power (power x n) m := by
  induction m with
  | zero => rfl
  | succ m ih => rw [Nat.mul_succ, power_add, ih, power_succ (power x n) m]

theorem power_distrib (x y : C) (n : Nat) :
    power (x*y) n = power x n * power y n := by
  induction n with
  | zero => exact (Factors.oneMul 1).symm
  | succ n ih =>
    rw [power, ih, power_succ x n, power_succ y n]
    ac_rfl

theorem power_last (x : C) {n : Nat} (hn : 0 < n) :
    power x (n-1) * x = power x n := by
  cases n with
  | zero => omega
  | succ n => rfl

/-- A character on a unit group. Only the two defining equations are needed. -/
structure Character (G C : Type) [One G] [Mul G] [Factors C] where
  val : G → C
  unit : val 1 = 1
  mul : ∀ x y, val (x*y) = val x * val y

variable {G : Type} [One G] [Mul G]

theorem Character.power (H : Character G C) (x : G) (j : Nat) :
    H.val (LocalContact.power x j) = LocalContact.power (H.val x) j := by
  induction j with
  | zero => exact H.unit
  | succ j ih => simp only [LocalContact.power, H.mul, ih]

/-- A boundary test with one repeated orbit. The list gives one multiplicity
per irreducible constituent of LB, with repetitions allowed. -/
def orbitProduct (f : G) : List Nat → G
  | [] => 1
  | m :: ms => power f m * orbitProduct f ms

theorem orbit_eval (H : Character G C) (f : G) (ms : List Nat) :
    H.val (orbitProduct f ms) = power (H.val f) ms.sum := by
  induction ms with
  | nil => exact H.unit
  | cons m ms ih =>
    rw [orbitProduct, H.mul, H.power, ih, List.sum_cons, power_add]

/-- If the common orbit has multiplicity m in L, total degree makes the
character evaluation for LB the b-th power of the evaluation for L. -/
theorem orbit_eval_repeat (H : Character G C) (f : G) (ms : List Nat)
    {m b : Nat} (degree : ms.sum = m*b) :
    H.val (orbitProduct f ms) = power (H.val (power f m)) b := by
  rw [orbit_eval, degree, H.power, power_mul]

/-- gamma(XY) = gamma(Y)^(n-1) gamma(Y det X) h, with n = rank X.
The scalar h is the endpoint evaluation or 1 in a strict cut. -/
def Endpoint (n : Nat) (base twisted h value : C) : Prop :=
  value = power base (n-1) * twisted * h

theorem expand_endpoint {n : Nat} (hn : 0 < n) {base twisted h value d : C}
    (eval : Endpoint n base twisted h value) (shift : twisted = base * d) :
    value = power base n * d * h := by
  unfold Endpoint at eval
  rw [eval, shift, ← Factors.assoc (power base (n-1)), power_last _ hn]

/-- Tame twist by χ at L, and the rank-zero tame product identity at L.
Here t, tχ, tρ, tχρ denote gamma of the corresponding twists of L. -/
structure TameLaw (t tχ tρ tχρ dχ : C) : Prop where
  shift : tχ = t * dχ
  product : tχρ * t = tχ * tρ

theorem TameLaw.second {t tχ tρ tχρ dχ : C} (law : TameLaw t tχ tρ tχρ dχ) :
    tχρ = tρ * dχ := by
  apply Factors.cancel (z := t)
  rw [law.product, law.shift]
  ac_rfl

/-- The two responses of B at L and Lχ agree because their leading digits
agree. This proves gamma(LBχ)/gamma(LB) = dχ^b. -/
theorem tame_quotient {b : Nat} (hb : 0 < b)
    {t tχ tρ tχρ dχ hB gB gBχ : C}
    (law : TameLaw t tχ tρ tχρ dχ)
    (row : Endpoint b t tρ hB gB)
    (twisted : Endpoint b tχ tχρ hB gBχ) :
    gBχ = gB * power dχ b := by
  unfold Endpoint at row twisted
  rw [twisted, row, law.second, law.shift, power_distrib, ← power_last dχ hb]
  ac_rfl

/-- Reduction also valid for a strict reciprocal cut with both responses
equal to 1 and the tame quotient obtained from a separate twist theorem. -/
theorem mixed_reduction {u b : Nat} (hu : 0 < u)
    {t tχ dχ hU hUB gU gB gBχ gUB : C}
    (shift : tχ = t * dχ)
    (twist : gBχ = gB * power dχ b)
    (first : Endpoint u t tχ hU gU)
    (mixed : Endpoint u gB gBχ hUB gUB)
    (repeatEval : hUB = power hU b) :
    gUB * power t (u*b) = power gU b * power gB u := by
  rw [expand_endpoint hu mixed twist, repeatEval, expand_endpoint hu first shift,
    power_distrib, power_distrib, power_mul]
  ac_rfl

/-- General mixed factor cancellation for arbitrary positive ranks. The
inputs use a common orbit for L and the constituents of LB, the total
multiplicity identity and the three individual endpoint comparisons. -/
theorem mixed_cancellation {u b : Nat} (hu : 0 < u) (hb : 0 < b)
    {t tχ tρ tχρ dχ gU gB gBχ gUB hB : C}
    (law : TameLaw t tχ tρ tχρ dχ)
    (H : Character G C) (f : G) (ms : List Nat) {m : Nat}
    (degree : ms.sum = m*b)
    (first : Endpoint u t tχ (H.val (power f m)) gU)
    (second : Endpoint b t tρ hB gB)
    (twisted : Endpoint b tχ tχρ hB gBχ)
    (mixed : Endpoint u gB gBχ (H.val (orbitProduct f ms)) gUB) :
    gUB * power t (u*b) = power gU b * power gB u := by
  exact mixed_reduction hu law.shift (tame_quotient hb law second twisted)
    first mixed (orbit_eval_repeat H f ms degree)

/-- Expand the high factor into its standard, determinant and two
individual character contributions. -/
theorem individual_factors {u b : Nat} (hu : 0 < u) (hb : 0 < b)
    {t tχ tρ tχρ dχ dρ gB gBχ gUB hU hB : C}
    (law : TameLaw t tχ tρ tχρ dχ) (shiftρ : tρ = t * dρ)
    (second : Endpoint b t tρ hB gB)
    (twisted : Endpoint b tχ tχρ hB gBχ)
    (mixed : Endpoint u gB gBχ (power hU b) gUB) :
    gUB = power t (u*b) * (power dχ b * power dρ u) *
      (power hU b * power hB u) := by
  have twist := tame_quotient hb law second twisted
  rw [expand_endpoint hu mixed twist, expand_endpoint hb second shiftρ,
    power_distrib, power_distrib, Nat.mul_comm u b, power_mul]
  ac_rfl

/- The units with coefficients in the prime field inside G₃ over F₄.
They suffice because the high line has digit one. -/
structure Jet where
  linear : Bool
  quadratic : Bool
  cubic : Bool

instance : One Jet := ⟨⟨false, false, false⟩⟩

instance : Mul Jet := ⟨fun x y =>
  ⟨Bool.xor x.linear y.linear,
   Bool.xor (Bool.xor x.quadratic y.quadratic) (x.linear && y.linear),
   Bool.xor (Bool.xor x.cubic y.cubic)
     (Bool.xor (x.linear && y.quadratic) (x.quadratic && y.linear))⟩⟩

def linearUnit : Jet := ⟨true, false, false⟩
def quadraticUnit : Jet := ⟨false, true, false⟩

theorem square_linear : power linearUnit 2 = quadraticUnit := rfl
theorem square_quadratic : power quadraticUnit 2 = 1 := rfl
theorem fourth_linear : power linearUnit 4 = 1 := rfl

/-- The forward cutoff j*(n-w) ≤ w at h = 1. -/
def Cutoff (n w : Nat) (H : Character Jet C) : Prop :=
  ∀ x y : Jet,
    (n-w ≤ w → x.linear = y.linear) →
    (2*(n-w) ≤ w → x.quadratic = y.quadratic) →
    (3*(n-w) ≤ w → x.cubic = y.cubic) →
    H.val x = H.val y

theorem high_sign (H : Character Jet C) : power (H.val quadraticUnit) 2 = 1 := by
  rw [← H.power, square_quadratic, H.unit]

theorem lower_trivial {w : Nat} {H : Character Jet C}
    (cut : Cutoff 4 w H) (small : w ≤ 2) :
    H.val quadraticUnit = 1 := by
  rw [← H.unit]
  exact cut _ _ (fun _ => rfl) (by intro; omega) (by intro; omega)

/-- The fourth power kills the entire contribution from the quadratic row.
For quartic Swan below three the cutoff also kills the remaining sign. -/
theorem endpoint_sign (H K : Character Jet C) {w : Nat}
    (low : w < 4) (cut : Cutoff 4 w H) :
    power (H.val linearUnit) 2 * power (K.val linearUnit) 4 =
    if w = 3 then H.val quadraticUnit else 1 := by
  rw [← H.power, ← K.power, square_linear, fourth_linear, K.unit,
    Factors.comm, Factors.oneMul]
  split
  · rfl
  · exact lower_trivial cut (by omega)

/-- Rank four against rank two at any residual levels below one.
The high line has digit one. The mixed endpoint is evaluated on
(1+T)². The other two endpoint comparisons use 1+T. -/
theorem quartic_quadratic {t tχ tρ tχρ dχ dρ gB gBχ gUB : C}
    (law : TameLaw t tχ tρ tχρ dχ) (shiftρ : tρ = t * dρ)
    (H K : Character Jet C) {w : Nat} (low : w < 4) (cut : Cutoff 4 w H)
    (second : Endpoint 2 t tρ (K.val linearUnit) gB)
    (twisted : Endpoint 2 tχ tχρ (K.val linearUnit) gBχ)
    (mixed : Endpoint 4 gB gBχ (H.val (power linearUnit 2)) gUB) :
    gUB = power t 8 * (power dχ 2 * power dρ 4) *
      (if w = 3 then H.val quadraticUnit else 1) := by
  rw [H.power] at mixed
  rw [individual_factors (by decide) (by decide) law shiftρ second twisted mixed,
    endpoint_sign H K low cut]

#print axioms orbit_eval_repeat
#print axioms tame_quotient
#print axioms mixed_reduction
#print axioms mixed_cancellation
#print axioms individual_factors
#print axioms high_sign
#print axioms endpoint_sign
#print axioms quartic_quadratic

end LocalContact

