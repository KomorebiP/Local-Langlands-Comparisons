import BinaryLL.Wild675

/-!
Centered inverse for the wild quadratic residual.  An input consists of
the conductor-drop orbit, the square of one line value, and two
coincident values.  Local integral and conductor formulas are inputs
to this finite model. Exponents of roots of unity are additive.
-/

set_option autoImplicit false
namespace BinaryLL.WildLift
open BinaryLL.Wild675

abbrev Orbit := Fin 3
abbrev Bit := Fin 2
abbrev Phase := Fin 30

def h (o : Orbit) : Exp := if o = 1 then 14 else rep o
def g (o : Orbit) : Exp := if o = 0 then 0 else if o = 1 then 13 else 14

def diff (o : Orbit) (a : Fin 4) : K :=
  plus (digit (rep o)) (digit (frob a (rep o)))

theorem line_argument : ∀ o : Orbit,
    digit (h o) = plus (digit (rep o)) (if o = 1 then 1 else 0) := by
  decide +kernel

theorem discriminant_argument : ∀ o : Orbit,
    digit (g o) = mul (diff o 1) (mul (diff o 2) (diff o 3)) := by
  decide +kernel

def invK (x : K) : K :=
  let x₂ := squareK x
  let x₄ := squareK x₂
  mul (mul x₂ x₄) (squareK x₄)

theorem inverse : ∀ x : K, x ≠ 0 → mul x (invK x) = 1 := by decide +kernel

def traceK (x : K) : K :=
  let y := plus x (squareK x)
  plus y (squareK (squareK y))

theorem trace_bit : ∀ x : K, (traceK x).val < 2 := by decide +kernel

def correction (o : Orbit) (i : Exp) : Bit :=
  let q := plus (invK (diff o 1)) (plus (invK (diff o 2)) (invK (diff o 3)))
  ⟨(traceK (mul (digit i) q)).val,trace_bit _⟩

def doubleExp (i : Exp) : Phase := ⟨2*i.val,by omega⟩
def halve (x : Phase) : Exp := ⟨x.val / 2,by omega⟩
def parity (x : Phase) : Bit := ⟨x.val % 2,by omega⟩
def phase (r : Bit) (j : Exp) : Phase := 15 * (⟨r.val, by omega⟩ : Phase) - doubleExp j

theorem ratio : ∀ r : Bit, ∀ u v : Exp,
    halve (phase r u - phase r v) = v-u := by decide +kernel

theorem sign : ∀ r : Bit, ∀ j : Exp, parity (phase r j) = r := by decide +kernel

theorem flip : ∀ r : Bit, ∀ j : Exp,
    phase (r+1) j = phase r j + 15 ∧ phase (r+1) j ≠ phase r j := by decide +kernel

theorem square_root : ∀ j : Exp, 2 * (8 * j) = j := by decide +kernel

def squareLine (o : Orbit) (j : Exp) := -(2*j*h o)
def readLine (o : Orbit) (u : Exp) : Exp :=
  u * (if o = 0 then 7 else if o = 1 then 8 else 1)

theorem tame_inverse : ∀ o : Orbit, ∀ j : Exp, readLine o (squareLine o j) = j := by
  decide +kernel

structure Center where
  orbit : Orbit
  z : Exp
  delta : Exp
  lift : Bit
  deriving DecidableEq

def encode (x : Center) : Fin 1350 :=
  ⟨2*(index x.orbit x.z x.delta).val + x.lift.val, by omega⟩

def unpack (n : Fin 1350) : Center :=
  ⟨⟨n.val / 450, by omega⟩, ⟨n.val / 30 % 15, by omega⟩,
   ⟨n.val / 2 % 15, by omega⟩, ⟨n.val % 2, by omega⟩⟩

theorem unpack_encode (x : Center) : unpack (encode x) = x := by
  cases x
  unfold encode unpack index
  congr 1 <;> apply Fin.ext <;> dsimp <;> omega

theorem encode_unpack (n : Fin 1350) : encode (unpack n) = n := by
  apply Fin.ext
  dsimp [unpack, encode, index]
  omega

def coincident (x : Center) (k : Exp) : Phase :=
  phase (x.lift + correction x.orbit x.z) ((8*x.delta+k)*(x.z + 2*g x.orbit))

structure Observed where
  orbit : Orbit
  line : Exp
  value : Phase
  twist : Phase

def observe (x : Center) : Observed :=
  ⟨x.orbit, squareLine x.orbit x.delta, coincident x 0, coincident x 1⟩

def decode (a : Observed) : Center :=
  let i := halve (a.value - a.twist) - 2*g a.orbit
  ⟨a.orbit, i, readLine a.orbit a.line, parity a.value - correction a.orbit i⟩

theorem retrieve_z (x : Center) :
    halve (coincident x 0 - coincident x 1) - 2*g x.orbit = x.z := by
  unfold coincident
  rw [ratio]
  have cancel : ∀ a b : Exp, (a+1)*b - (a+0)*b = b := by decide +kernel
  have drop : ∀ a b : Exp, a+b-b = a := by decide +kernel
  rw [cancel, drop]

theorem decode_observe (x : Center) : decode (observe x) = x := by
  dsimp only [decode, observe]
  rw [retrieve_z, tame_inverse]
  unfold coincident
  rw [sign, show ∀ a b : Bit, a+b-b = a by decide]

theorem separates (m n : Fin 1350) (eq : observe (unpack m) = observe (unpack n)) :
    m = n := by
  have e := congrArg decode eq
  rw [decode_observe,decode_observe] at e
  exact (encode_unpack m).symm.trans ((congrArg encode e).trans (encode_unpack n))

theorem coincident_flip (x : Center) (k : Exp) :
    coincident { x with lift := x.lift + 1 } k = coincident x k + 15 := by
  have comm : ∀ a b : Bit, a+1+b = a+b+1 := by decide
  dsimp only [coincident]
  rw [comm]
  exact (flip _ _).1

theorem swans : 4 * (1+3*2) = 28 ∧ 28 % 8 = 4 ∧ 32 % 8 = 0 := by decide

end BinaryLL.WildLift
