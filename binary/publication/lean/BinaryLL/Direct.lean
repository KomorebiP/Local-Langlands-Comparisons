import BinaryLL.BoundedRule

/-! The orbit formulae and local analytic factor identities are external inputs. -/
set_option autoImplicit false
namespace BinaryLL.Direct
open BinaryLL.BoundedRule

def single := (List.range 8).map (torsionOne 2 8)
def induced := (List.range 8).map fun j => families 2 8 j - torsionOne 2 8 j
def outer := (rows 4 4).sum + 3 * (rows 16 2).sum + 30 * (rows 256 1).sum

set_option maxRecDepth 4096
set_option maxHeartbeats 3000000

theorem division :
    single = [0,1,1,4,6,16,28,64] ∧
    induced = [30,0,4,0,67,0,70,0] ∧
    single.sum = 120 ∧ induced.sum = 171 ∧ outer = 9033 ∧
    outer + induced.sum = 9204 ∧
    outer + induced.sum + single.sum = 9324 := by decide +kernel

def lower (r j : Nat) :=
  ((List.range (min r (r*j/4+1))).map (families 2 r)).sum - families 2 r 0
def cost (j : Nat) :=
  if j = 0 then 7 else
  1 + lower 1 j + lower 2 j + lower 3 j + lower 4 j +
    (if j < 4 then 0 else if j < 6 then 1 else if j = 6 then 2 else 3)

theorem costs :
    [lower 1 7,lower 2 7,lower 3 7,lower 4 7] = [0,1,3,10] ∧
    (List.range 8).map cost = [7,2,9,15,16,16,17,18] ∧
    (List.range 8).map (fun j => 8 / (8 - j)) = [1,1,1,1,2,2,4,8] := by
  decide +kernel

structure Code where
  p : Int
  q : Int
  r : Int
  top : Int

def Valid (j : Nat) (c : Code) :=
  0 ≤ c.p ∧ c.p < 8 ∧ 0 ≤ c.q ∧ c.q < 8 ∧ 0 ≤ c.r ∧ c.r < 8 ∧
  c.top = (if j = 7 then 4 else 0) ∧
  (j < 4 → c.p = 0) ∧ (j < 6 → c.q = 0) ∧ (j < 7 → c.r = 0)

def Same (j : Nat) (x y : Code) :=
  (4 ≤ j → x.p = y.p) ∧
  (6 ≤ j → (x.q - x.p) % 8 = (y.q - y.p) % 8) ∧
  (7 ≤ j → (-3*x.p - x.q - x.r) % 8 = (-3*y.p - y.q - y.r) % 8)

theorem recover {j : Nat} {x y : Code}
    (hx : Valid j x) (hy : Valid j y) (h : Same j x y) : x = y := by
  cases x
  cases y
  simp only [Same] at h
  simp only [Valid] at hx hy
  simp only [Code.mk.injEq]
  split at hx <;> split at hy <;> omega

inductive Test (L T U H : Type) where
  | tame (k : T)
  | low (k : L)
  | one (k : U)
  | high (k : H)

/-- One can compare two split candidates or a split and an arithmetic row. -/
theorem all_tests {L T U H P A S : Type} (j : Nat)
    (read : P → Test L T U H → A) (standard : P → S) (code : P → Code)
    (valid : ∀ p, Valid j (code p))
    (tame : ∀ p q, standard p = standard q → ∀ k, read p (.tame k) = read q (.tame k))
    (one : ∀ p q, code p = code q → ∀ k, read p (.one k) = read q (.one k))
    (high : ∀ p q k, read p (.high k) = read q (.high k))
    (p q : P) (w : standard p = standard q)
    (low : ∀ k, read p (.low k) = read q (.low k))
    (probes : Same j (code p) (code q)) : ∀ k, read p k = read q k := by
  intro k
  cases k with
  | tame i => exact tame p q w i
  | low i => exact low i
  | one i => exact one p q (recover (valid p) (valid q) probes) i
  | high i => exact high p q i

/-- Sign exponent in the product of the two transformed virtual sheaves. -/
theorem fourier_sign (n m j w r s : Nat) (hn : n = j+r) (hm : m = w+s) :
    m*j+n*w+j*s+w*r = 2*(j*w+j*s+w*r) := by
  subst n
  subst m
  simp only [Nat.add_mul, Nat.two_mul]
  simp only [Nat.mul_comm w j, Nat.mul_comm s j, Nat.mul_comm r w]
  omega

/-- The diagonal block elimination in SixGraph (6). The two block
spaces have been identified by the numbered bases. No commutation
between Q and v, or between p and either one, is assumed. -/
theorem graph {R : Type} [Add R] [Mul R] [Sub R] [OfNat R 1]
    (assoc : ∀ a b c : R, (a*b)*c = a*(b*c))
    (submul : ∀ a b c : R, (a-b)*c = a*c-b*c)
    (addmul : ∀ a b c : R, (a+b)*c = a*c+b*c)
    (muladd : ∀ a b c : R, a*(b+c) = a*b+a*c)
    (oneL : ∀ a : R, 1*a = a) (oneR : ∀ a : R, a*1 = a)
    (cancel : ∀ a b c d : R, (a+b)+(c+d)-d = (a+c)+b)
    (p Q v t : R) (inv : t*(1+v*Q)=1) :
    (1+p-p*Q*t*v)*(1+Q*v) = 1+p+Q*v := by
  have move : v*(1+Q*v) = (1+v*Q)*v := by
    rw [muladd, addmul, oneR, oneL, assoc]
  rw [submul, assoc (p*Q*t), move, ← assoc (p*Q*t),
    assoc (p*Q) t, inv, oneR, addmul, oneL, muladd, oneR, assoc p Q, cancel]

/-- A signed multiplicity function for the four leading-bit classes.
The zero exponent cancels, leaving two copies of the inverse phase. -/
def bitTerm (i j : Bool) (k : Bool) : Int :=
  if (i ^^ j) = k then (if i && j then -1 else 1) else 0

theorem fourth_cut (k : Bool) :
    bitTerm false false k + bitTerm false true k +
    bitTerm true false k + bitTerm true true k = (if k then 2 else 0) := by
  cases k <;> decide

end BinaryLL.Direct

