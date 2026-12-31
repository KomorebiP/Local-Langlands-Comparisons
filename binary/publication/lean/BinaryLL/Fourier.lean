import Std
/-!
Orthogonality used to recover the centered standard invariant. Write
f=P(1+T^b Z) mod T^(2b), with P a unit and deg P < b. Reverse the
b coefficients of Z, so the degree-(2b-1) coefficient of f is P·Z.
The high character is the sign of A·Z. We compute the entire sum in Z.
-/
namespace BinaryLL.Fourier

abbrev Word (n : Nat) := Fin n → Bool

def cons {n : Nat} (v : Bool) (w : Word n) : Word (n+1) := Fin.cases v w

def tail {n : Nat} (w : Word (n+1)) : Word n := fun i => w i.succ

@[simp] theorem head_cons {n} (a : Bool) (x : Word n) : cons a x 0 = a := rfl

@[simp] theorem tail_cons {n} (a : Bool) (x : Word n) :
    tail (cons a x) = x := by
  funext i
  simp [cons,tail]

theorem word_ext {n : Nat} (x y : Word (n+1)) :
    x = y ↔ x 0 = y 0 ∧ tail x = tail y := by
  constructor
  · intro h
    subst y
    simp
  · rintro ⟨h,k⟩
    funext i
    exact Fin.cases h (fun j => congrFun k j) i

instance decWord : (n : Nat) → DecidableEq (Word n)
  | 0, _, _ => isTrue (funext (fun i => Fin.elim0 i))
  | n+1, x, y =>
    letI := decWord n
    decidable_of_iff _ (word_ext x y).symm

def sum : (n : Nat) → (Word n → Int) → Int
  | 0, f => f (fun _ => false)
  | n+1, f =>
    sum n (fun w => f (cons false w)) + sum n (fun w => f (cons true w))

def sign : (n : Nat) → Word n → Word n → Int
  | 0, _, _ => 1
  | n+1, p, z =>
    (if p 0 && z 0 then (-1 : Int) else 1) * sign n (tail p) (tail z)

theorem sign_cases (n) (p z : Word n) : sign n p z = 1 ∨ sign n p z = -1 := by
  induction n with
  | zero => simp [sign]
  | succ n ih =>
    rw [sign]
    rcases ih (tail p) (tail z) with h | h <;> rw [h] <;> split <;> decide

theorem sum_neg (n) (f : Word n → Int) :
    sum n (fun w => - f w) = - sum n f := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [sum,sum,ih (fun w => f (cons false w)),ih (fun w => f (cons true w))]
    omega

theorem sum_sub (n) (f g : Word n → Int) :
    sum n (fun w => f w - g w) = sum n f - sum n g := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [sum,sum,sum,ih (fun w => f (cons false w)) (fun w => g (cons false w)),
      ih (fun w => f (cons true w)) (fun w => g (cons true w))]
    omega

theorem sum_twice (n) (f : Word n → Int) :
    sum n (fun w => 2 * f w) = 2 * sum n f := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [sum,sum,ih (fun w => f (cons false w)),ih (fun w => f (cons true w))]
    omega

/-- The full Walsh correlation in every dimension. -/
theorem orthogonal (n) (p a : Word n) :
    sum n (fun w => sign n p w * sign n a w) = if p = a then 2^n else 0 := by
  induction n with
  | zero =>
    have eq : p = a := funext (fun i => Fin.elim0 i)
    simp [sum,sign,eq]
  | succ n ih =>
    simp only [sum,word_ext,Int.pow_succ]
    have t := ih (tail p) (tail a)
    cases hp : p 0 <;> cases ha : a 0 <;>
      simp [sign,hp,ha,Int.neg_mul,Int.mul_neg] <;>
      simp [sum_neg, t] <;> split <;> omega

def topSum (n : Nat) (p a : Word n) :=
  sum n (fun w => if sign n p w = -1 then sign n a w else 0)

/-- Filter on the top coefficient by subtracting off the P-character. -/
theorem doubled (n) (p a : Word n) :
    2 * topSum n p a =
    sum n (fun w => sign n a w) - sum n (fun w => sign n p w * sign n a w) := by
  unfold topSum
  rw [← sum_twice, ← sum_sub]
  apply congrArg (sum n)
  funext w
  rcases sign_cases n p w with h | h <;> simp [h] <;> omega

theorem unit_zero (n) (a : Word (n+1)) (ha : a 0 = true) :
    sum (n+1) (fun w => sign (n+1) a w) = 0 := by
  rw [sum]
  simp [sign,ha,Int.neg_mul,sum_neg]
  exact Int.add_right_neg _

/-- The coefficient sum for rank 2*(n+1), including the minus sign.
    This is the high-unit calculation, before summing against H(P). -/
theorem standard_coefficient (n) (p a : Word (n+1)) (ha : a 0 = true) :
    topSum (n+1) p a = if p = a then -(2^n : Int) else 0 := by
  have h := doubled (n+1) p a
  rw [unit_zero n a ha,orthogonal,Int.pow_succ] at h
  split <;> split at h <;> first | contradiction | omega

end BinaryLL.Fourier
