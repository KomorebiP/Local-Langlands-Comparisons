import High

/-!
The rank-five ambiguity at Swan six. The quotient after determining
degree six by a square lives on G_5. The explicit bit below is p₅ + p₁.
-/
namespace Fifth
open LocalHigh LocalContact

def cubic : Unit5 := ⟨true,false,true,false,false⟩

def bit (x : Unit5) : Bool :=
  (x.b && x.c) ^^ (x.a && x.c) ^^ (x.a && x.d) ^^ x.e

theorem signLaw (x y : Unit5) : bit (x*y) = (bit x ^^ bit y) := by
  rcases x with ⟨a,b,c,d,e⟩
  rcases y with ⟨f,g,h,i,j⟩
  change bit (Unit5.mk (a ^^ f) (b ^^ g ^^ (a && f))
    (c ^^ h ^^ (a && g) ^^ (b && f))
    (d ^^ i ^^ (a && h) ^^ (b && g) ^^ (c && f))
    (e ^^ j ^^ (a && i) ^^ (b && h) ^^ (c && g) ^^ (d && f))) = _
  cases a <;> cases f <;> cases b <;> cases g <;>
    simp [bit,Bool.xor_left_comm,Bool.xor_comm]

theorem missing : bit 1 = false ∧ bit P = false ∧ bit Q = false ∧
    bit W = true ∧ bit cubic = true := by decide

theorem cubicWord : cubic * W = (Q * Q) * Q := by rfl

theorem repair {C : Type} [Factors C] (H K : Character Unit5 C)
    (p : H.val P = K.val P) (q : H.val Q = K.val Q)
    (c : H.val cubic = K.val cubic) (x : Unit5) : H.val x = K.val x := by
  apply determine H K p q
  have eq : H.val (cubic * W) = K.val (cubic * W) := by
    rw [cubicWord,H.mul,H.mul,q,K.mul,K.mul]
  rw [H.mul,K.mul,c, Factors.comm (K.val cubic), Factors.comm (K.val cubic)] at eq
  exact Factors.cancel eq

#print axioms signLaw
#print axioms missing
#print axioms cubicWord
#print axioms repair
end Fifth
