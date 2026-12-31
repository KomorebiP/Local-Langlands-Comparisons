import Digit

/-!
The reverse numerator at an equal half-level meeting, with unnormalized
indicators and counting measure. Write H = (1,b). Then ker H consists
of k(r) = (b*r,r). The translated indicator is supported on matrices
k(s) H^σ. The change to this coordinate is justified below from the
companion matrix of a+b. The local reduction to this finite sum is
a mathematical input to the calculation.
-/
namespace LocalReverse
open LocalDigit

def zero : F := (false,false)
def add (x y : F) : F := (x.1 ^^ y.1,x.2 ^^ y.2)
def all4 (f : F → Int) : Int :=
  f zero + f (true,false) + f (false,true) + f (true,true)

-- (1,b) C = (0,d) for C = [[b,p],[1,q+b]].
def det (p q b : F) := add p (times b (add q b))

theorem nonzero (p q b : F)
    (h : add (add (sq b) (times q b)) p ≠ zero) :
    det p q b ≠ zero := by
  rcases p with ⟨x,y⟩
  rcases q with ⟨z,t⟩
  rcases b with ⟨u,v⟩
  revert h
  cases x <;> cases y <;> cases z <;> cases t <;> cases u <;> cases v <;> decide

-- The top scalar of E₁₂ is s*d². The inverse coordinate change is
-- multiplication by d, since d³ = 1.
theorem reindex (s d : F) (h : d ≠ zero) :
    times (times s (sq d)) d = s ∧ times (times s d) (sq d) = s := by
  rcases d with ⟨x,y⟩
  rcases s with ⟨z,t⟩
  revert h
  cases x <;> cases y <;> cases z <;> cases t <;> decide

-- Entrywise calculation of C E₁₂(s d²) = k(s) H^σ C^σ.
-- Factor the rank-one products to keep the arithmetic small.
def one : F := (true,false)
abbrev Mat := (F × F) × (F × F)
def outer (x y u v : F) : Mat :=
  ((times x u,times x v),(times y u,times y v))

theorem row (b p q : F) :
    (add (sq b) (times (sq b) one), add (sq p) (times (sq b) (sq (add q b)))) =
    (zero,sq (det p q b)) := by
  rcases p with ⟨x,y⟩
  rcases q with ⟨z,t⟩
  rcases b with ⟨u,v⟩
  cases x <;> cases y <;> cases z <;> cases t <;> cases u <;> cases v <;> decide

private theorem rescale (b s d : F) :
    outer b one zero (times s (sq d)) =
    outer (times b s) s zero (sq d) := by
  rcases b with ⟨x,y⟩
  rcases s with ⟨z,t⟩
  rcases d with ⟨u,v⟩
  cases x <;> cases y <;> cases z <;> cases t <;> cases u <;> cases v <;> decide

theorem translate (b p q s : F) :
    outer b one zero (times s (sq (det p q b))) =
    outer (times b s) s (add (sq b) (times (sq b) one))
      (add (sq p) (times (sq b) (sq (add q b)))) := by
  have h := row b p q
  rw [rescale, (Prod.mk.inj h).1, (Prod.mk.inj h).2]


-- Write a two by two matrix by columns. The first column is k(s),
-- and the second is b² k(s). Membership in L means the first column
-- and the bottom entry of the second are zero.
def meets (b r s : F) : Prop :=
  add (times b r) (times b s) = zero ∧ add r s = zero ∧
  add (times (sq b) r) (times (sq b) s) = zero
instance (b r s : F) : Decidable (meets b r s) := by
  unfold meets
  infer_instance

theorem unique (b r s : F) : meets b r s ↔ s = r := by
  rcases b with ⟨x,y⟩
  rcases r with ⟨z,t⟩
  rcases s with ⟨u,v⟩
  cases x <;> cases y <;> cases z <;> cases t <;> cases u <;> cases v <;> decide

-- H^σ k(s)^σ = 0, the middle scalar in the rank-one matrix
-- w H^σ (k(s) H^σ)^σ. Its trace after multiplication is (H w) times
-- this scalar.
def middle (b s : F) := add (sq (times b s)) (times (sq b) (sq s))
def sign (b s x y : F) : Int :=
  if (times (add x (times b y)) (middle b s)).2 then -1 else 1

theorem vanishes (b s : F) : middle b s = zero := by
  rcases b with ⟨x,y⟩
  rcases s with ⟨u,v⟩
  cases x <;> cases y <;> cases u <;> cases v <;> decide

theorem phase (b s x y : F) : sign b s x y = 1 := by
  unfold sign
  rw [vanishes]
  generalize add x (times b y) = h
  rcases h with ⟨u,v⟩
  cases u <;> cases v <;> decide

def coefficient (b r x y : F) : Int :=
  all4 fun s => if meets b r s then sign b s x y else 0

theorem single (b r x y : F) : coefficient b r x y = 1 := by
  simp only [coefficient, all4, unique, phase]
  rcases r with ⟨j,k⟩
  cases j <;> cases k <;> decide

def numerator (b : F) : Int :=
  all4 fun r => all4 fun x => all4 fun y => coefficient b r x y

theorem reverse_sum (b : F) : numerator b = 64 := by
  simp only [numerator, single]
  rfl

#print axioms nonzero
#print axioms reindex
#print axioms row
#print axioms translate
#print axioms unique
#print axioms vanishes
#print axioms phase
#print axioms single
#print axioms reverse_sum
end LocalReverse


