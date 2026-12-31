import Std

/-!
Binary principal units modulo T⁶ and their quotients modulo T³, T⁴, T⁵.
A Boolean coefficient is a residue in F₂. The coefficient field of a
multiplicative map can be replaced here by any standard Lean semiring.
-/

set_option autoImplicit false
namespace BinaryLL.Jet
open Lean.Grind

/-- The element 1 + aT + bT² + cT³ + dT⁴ + eT⁵ modulo T⁶. -/
structure Unit6 where
  a : Bool
  b : Bool
  c : Bool
  d : Bool
  e : Bool
  deriving Repr, DecidableEq

instance : OfNat Unit6 1 := ⟨⟨false,false,false,false,false⟩⟩

instance : Mul Unit6 where
  mul x y := ⟨x.a ^^ y.a,
    x.b ^^ y.b ^^ (x.a && y.a),
    x.c ^^ y.c ^^ (x.a && y.b) ^^ (x.b && y.a),
    x.d ^^ y.d ^^ (x.a && y.c) ^^ (x.b && y.b) ^^ (x.c && y.a),
    x.e ^^ y.e ^^ (x.a && y.d) ^^ (x.b && y.c) ^^ (x.c && y.b) ^^ (x.d && y.a)⟩

def power (x : Unit6) : Nat → Unit6
  | 0 => 1
  | n+1 => power x n * x

instance : Pow Unit6 Nat := ⟨power⟩

def g₁ : Unit6 := ⟨true,false,false,false,false⟩
def q : Unit6 := ⟨true,true,false,false,false⟩
def g₃ : Unit6 := ⟨false,false,true,false,false⟩
def g₅ : Unit6 := ⟨false,false,false,false,true⟩

theorem third_probe : g₃ = g₁ * q := by rfl
theorem orders : g₁ ^ (8 : Nat) = 1 ∧ g₃ ^ (2 : Nat) = 1 ∧ g₅ ^ (2 : Nat) = 1 :=
  ⟨rfl,rfl,rfl⟩

/-- The coefficients of degrees one and two fix the two low bits of
the first exponent. Removing the degree-three generator then determines
the high bit s of that exponent, and finally the degree-five exponent. -/
def vBit (x : Unit6) := x.c ^^ (x.a && x.b)
def sBit (x : Unit6) := x.d ^^ (x.a && vBit x)
def wBit (x : Unit6) := x.e ^^ (x.a && sBit x) ^^ (x.b && vBit x)

def u (x : Unit6) := x.a.toNat + 2*x.b.toNat + 4*(sBit x).toNat
def v (x : Unit6) := (vBit x).toNat
def w (x : Unit6) := (wBit x).toNat

def build (i j k : Nat) := (g₁ ^ i * g₃ ^ j) * g₅ ^ k

theorem coordinate_bounds (x : Unit6) : u x < 8 ∧ v x < 2 ∧ w x < 2 := by
  obtain ⟨a,b,c,d,e⟩ := x
  cases a <;> cases b <;> cases c <;> cases d <;> cases e <;> decide

set_option maxRecDepth 4096 in
theorem reconstruct (x : Unit6) : build (u x) (v x) (w x) = x := by
  obtain ⟨a,b,c,d,e⟩ := x
  cases a <;> cases b <;> cases c <;> cases d <;> cases e <;> rfl

theorem recover {i j k : Nat} (hi : i < 8) (hj : j < 2) (hk : k < 2) :
    u (build i j k) = i ∧ v (build i j k) = j ∧ w (build i j k) = k := by
  have a : i = 0 ∨ i = 1 ∨ i = 2 ∨ i = 3 ∨ i = 4 ∨ i = 5 ∨ i = 6 ∨ i = 7 := by omega
  have b : j = 0 ∨ j = 1 := by omega
  have c : k = 0 ∨ k = 1 := by omega
  rcases a with h | h | h | h | h | h | h | h <;>
    rcases b with r | r <;> rcases c with t | t <;>
    subst i <;> subst j <;> subst k <;> exact ⟨rfl,rfl,rfl⟩

theorem unique_coordinates (x : Unit6) :
    ∃ i j k : Nat, i < 8 ∧ j < 2 ∧ k < 2 ∧ build i j k = x ∧
      ∀ l m n : Nat, l < 8 → m < 2 → n < 2 → build l m n = x →
        l = i ∧ m = j ∧ n = k := by
  obtain ⟨hu,hv,hw⟩ := coordinate_bounds x
  refine ⟨u x, v x, w x, hu, hv, hw, reconstruct x, ?_⟩
  intro l m n hl hm hn h
  have z := recover hl hm hn
  rw [h] at z
  exact ⟨z.1.symm, z.2.1.symm, z.2.2.symm⟩


/- Convolution adds the three recovered exponents with moduli 8, 2, 2. -/
set_option maxHeartbeats 2000000 in
theorem mul_coordinates (x y : Unit6) :
    u (x*y) = (u x + u y) % 8 ∧
    v (x*y) = (v x + v y) % 2 ∧ w (x*y) = (w x + w y) % 2 := by
  obtain ⟨a,b,c,d,e⟩ := x
  obtain ⟨f,g,h,i,j⟩ := y
  revert a b c d e f g h i j
  decide

section Evaluation
variable {F : Type} [Semiring F]

def Normalized (H : Unit6 → F) : Prop :=
  H 1 = 1 ∧ ∀ x y, H (x*y) = H x * H y

theorem map_power {H : Unit6 → F} (h : Normalized H) (x : Unit6) (i : Nat) :
    H (x ^ i) = H x ^ i := by
  induction i with
  | zero => rw [Semiring.pow_zero]; exact h.1
  | succ i ih =>
    change H (x ^ i * x) = H x ^ (i+1)
    rw [h.2, ih, Semiring.pow_succ]

/-- Three probe values suffice. No division or nonzero assumption occurs. -/
theorem probe_formula {H : Unit6 → F} (h : Normalized H) (x : Unit6) :
    H x = H g₁ ^ u x * (H g₁ * H q) ^ v x * H g₅ ^ w x := by
  calc H x = H (build (u x) (v x) (w x)) := congrArg H (reconstruct x).symm
       _ = _ := by
          unfold build
          rw [h.2, h.2, map_power h, map_power h, map_power h, third_probe, h.2]

theorem coefficient_formula {H : Unit6 → F} (h : Normalized H) (a b c d e : Bool) :
    let j := c ^^ (a && b)
    let s := d ^^ (a && j)
    let k := e ^^ (a && s) ^^ (b && j)
    H ⟨a,b,c,d,e⟩ = H g₁ ^ (a.toNat + 2*b.toNat + 4*s.toNat) *
      (H g₁ * H q) ^ j.toNat * H g₅ ^ k.toNat :=
  probe_formula h ⟨a,b,c,d,e⟩

theorem determined {H K : Unit6 → F} (h : Normalized H) (k : Normalized K)
    (a : H g₁ = K g₁) (b : H q = K q) (c : H g₅ = K g₅) : H = K := by
  funext x
  rw [probe_formula h x, probe_formula k x, a, b, c]

/-- Identity modulo T^n for a unit with constant term one. -/
def InKernel (n : Nat) (x : Unit6) : Prop :=
  (1 < n → x.a = false) ∧ (2 < n → x.b = false) ∧
  (3 < n → x.c = false) ∧ (4 < n → x.d = false) ∧ (5 < n → x.e = false)

/-- A multiplicative map pulled back along truncation is trivial here. -/
def KillsKernel (n : Nat) (H : Unit6 → F) : Prop :=
  ∀ x, InKernel n x → H x = 1

theorem determined_short {H K : Unit6 → F} {n : Nat} (hn : n ≤ 5)
    (h : Normalized H) (k : Normalized K) (htr : KillsKernel n H) (ktr : KillsKernel n K)
    (a : H g₁ = K g₁) (b : H q = K q) : H = K := by
  have top : InKernel n g₅ := by
    exact ⟨fun _ => rfl, fun _ => rfl, fun _ => rfl, fun _ => rfl, fun bad => by omega⟩
  exact determined h k a b ((htr g₅ top).trans (ktr g₅ top).symm)

theorem determined_five {H K : Unit6 → F} (h : Normalized H) (k : Normalized K)
    (htr : KillsKernel 5 H) (ktr : KillsKernel 5 K)
    (a : H g₁ = K g₁) (b : H q = K q) : H = K :=
  determined_short (by decide) h k htr ktr a b

theorem determined_four {H K : Unit6 → F} (h : Normalized H) (k : Normalized K)
    (htr : KillsKernel 4 H) (ktr : KillsKernel 4 K)
    (a : H g₁ = K g₁) (b : H q = K q) : H = K :=
  determined_short (by decide) h k htr ktr a b

/-- For the cubic truncation, the degree-one probe alone suffices. -/
theorem determined_three {H K : Unit6 → F} (h : Normalized H) (k : Normalized K)
    (htr : KillsKernel 3 H) (ktr : KillsKernel 3 K) (a : H g₁ = K g₁) : H = K := by
  have lower : InKernel 3 g₃ := by unfold InKernel; decide
  have top : InKernel 3 g₅ := by unfold InKernel; decide
  funext x
  have eq := reconstruct x
  calc
    H x = H (build (u x) (v x) (w x)) := congrArg H eq.symm
    _ = K (build (u x) (v x) (w x)) := by
      unfold build
      rw [h.2, h.2, k.2, k.2, map_power h, map_power h, map_power h,
        map_power k, map_power k, map_power k, htr g₃ lower, ktr g₃ lower,
        htr g₅ top, ktr g₅ top, a]
    _ = K x := congrArg K eq

end Evaluation
end BinaryLL.Jet

