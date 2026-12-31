import Contact

/-!
Rank bounds and determination of the high-test response over the binary
field. The two local response laws, their values at the probes, and
primitivity on the last unit layer are external mathematical inputs.
-/
namespace LocalHigh
open LocalContact

theorem cutoff (r v : Nat) (r4 : r ≤ 4) (up : r < v) :
    v < 6 * (v-r) ∧ (5*(v-r) ≤ v → r = 4 ∧ v = 5) := by omega

theorem small_range (r v : Nat) (pos : 1 ≤ r) (r4 : r ≤ 4)
    (up : r < v) (lo : v ≤ 2*r) :
    v = 2*r ∨ (r = 2 ∧ v = 3) ∨ (r = 3 ∧ (v = 4 ∨ v = 5)) ∨
      (r = 4 ∧ (v = 5 ∨ v = 6 ∨ v = 7)) := by omega

structure Unit5 where
  a : Bool
  b : Bool
  c : Bool
  d : Bool
  e : Bool
  deriving DecidableEq

instance : One Unit5 := ⟨⟨false,false,false,false,false⟩⟩
instance : Mul Unit5 := ⟨fun x y => ⟨
  x.a ^^ y.a,
  x.b ^^ y.b ^^ (x.a && y.a),
  x.c ^^ y.c ^^ (x.a && y.b) ^^ (x.b && y.a),
  x.d ^^ y.d ^^ (x.a && y.c) ^^ (x.b && y.b) ^^ (x.c && y.a),
  x.e ^^ y.e ^^ (x.a && y.d) ^^ (x.b && y.c) ^^ (x.c && y.b) ^^ (x.d && y.a)⟩⟩

def P : Unit5 := ⟨true,false,false,false,false⟩
def Q : Unit5 := ⟨true,true,false,false,false⟩
def W : Unit5 := ⟨false,false,false,false,true⟩
def pick (b : Bool) (u : Unit5) := if b then u else 1

-- P² = 1+T², P Q = 1+T³, P⁴ = 1+T⁴.
def factor (x : Unit5) :=
  let c := x.c ^^ (x.a && x.b)
  let d := x.d ^^ (x.a && c)
  let e := x.e ^^ (x.b && c) ^^ (x.a && d)
  pick x.a P * pick x.b (P*P) * pick c (P*Q) *
    pick d ((P*P)*(P*P)) * pick e W

theorem expansion (x : Unit5) : factor x = x := by
  rcases x with ⟨a,b,c,d,e⟩
  cases a <;> cases b <;> cases c <;> cases d <;> cases e <;> decide

variable {C : Type} [Factors C]
theorem pick_eval (H : Character Unit5 C) (b : Bool) (u : Unit5) :
    H.val (pick b u) = if b then H.val u else 1 := by
  cases b <;> simp [pick,H.unit]

theorem determine (H K : Character Unit5 C)
    (p : H.val P = K.val P) (q : H.val Q = K.val Q)
    (w : H.val W = K.val W) (x : Unit5) : H.val x = K.val x := by
  rw [← expansion x]
  simp only [factor, H.mul, K.mul, pick_eval, p, q, w]

#print axioms cutoff
#print axioms small_range
#print axioms expansion
#print axioms pick_eval
#print axioms determine
end LocalHigh
