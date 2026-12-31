import Std

/-!
Finite checks for Swan nine in rank eight. Bit i of a natural number
is the coefficient of T^i. All products are binary convolutions modulo
T^10. The numerical correspondence, the local factors and their analytic
comparison are external to these finite deductions.
-/
set_option autoImplicit false
namespace BinaryLL.Nine

set_option maxRecDepth 8192
set_option maxHeartbeats 5000000

/-- The contribution of the first n coefficients of the second factor. -/
def convolution : Nat → Nat → Nat → Nat
  | 0, _, _ => 0
  | n+1, x, y =>
    (if y % 2 = 1 then x else 0) ^^^ convolution n (2*x) (y/2)

def mul (x y : Nat) : Nat := convolution 10 x y % 1024
def g (i : Nat) : Nat := 1 + 2^i
def a : Nat := 7   -- 1 + T + T²
def b : Nat := 11  -- 1 + T + T³
def c : Nat := 13  -- 1 + T² + T³

def prod (l : List Nat) : Nat := l.foldl mul 1

/-- The numerical inversion at 9 only has a contribution from degree 8.
The four freely chosen cyclic factors have orders 16, 4, 2, 2. -/
theorem counts :
    (([1,2,4,8] : List Nat).map (fun d => (9*d)/8 - (8*d)/8)) = [0,0,0,1] ∧
    Nat.gcd 8 9 = 1 ∧ (2^9 - 2^8 : Nat) = 256 ∧
    (16*4*2*2 : Nat) = 256 ∧ (8*256 : Nat) = 2048 := by decide +kernel

theorem identities :
    prod [a,g 1] = g 3 ∧
    prod [b,c,g 1] = g 7 ∧
    prod [b,g 1,g 2,g 3,g 5] = prod [g 8,g 9] ∧
    prod [b,g 1,g 2,g 3,g 5,g 8,g 9] = 1 ∧
    prod [b,g 1,g 2,g 3,g 8,g 9] = g 5 := by decide +kernel

theorem squares :
    mul (g 1) (g 1) = g 2 ∧ mul (g 2) (g 2) = g 4 ∧
    mul (g 4) (g 4) = g 8 ∧ mul (g 3) (g 3) = g 6 ∧
    mul (g 8) (g 8) = 1 ∧ mul (g 6) (g 6) = 1 ∧
    mul (g 5) (g 5) = 1 ∧ mul (g 7) (g 7) = 1 ∧
    mul (g 9) (g 9) = 1 := by decide +kernel

/-- Correct successive coefficients using products with the binomials. -/
def synth (mask : Nat) : Nat → Nat
  | 0 => 1
  | j+1 =>
    let z := synth mask j
    if (mask ^^^ z).testBit (j+1) then mul z (g (j+1)) else z

theorem synth_complete :
    ∀ i : Fin 512, synth (2*i.val+1) 9 = 2*i.val+1 := by decide +kernel

/-- Take P to say that a mask is a unit on which two readings agree.
Multiplicativity makes this property closed under products. -/
theorem recover (P : Nat → Prop)
    (one : P 1) (closed : ∀ x y, P x → P y → P (mul x y))
    (p1 : P (g 1)) (pa : P a) (pb : P b) (pc : P c) (top : P (g 9))
    (mask : Nat) (odd : mask % 2 = 1) (small : mask < 1024) : P mask := by
  have fold : ∀ (l : List Nat) (z : Nat), P z → (∀ i ∈ l, P i) → P (l.foldl mul z) := by
    intro l
    induction l with
    | nil => intro z hz _; exact hz
    | cons i l ih =>
      intro z hz hi
      exact ih _ (closed _ _ hz (hi _ (by simp))) (fun j h => hi j (by simp [h]))
  have product : ∀ l, (∀ i ∈ l, P i) → P (prod l) := fun l => fold l 1 one
  obtain ⟨e3,e7,_,_,e5⟩ := identities
  obtain ⟨e2,e4,e8,e6,_⟩ := squares
  have p2 : P (g 2) := e2 ▸ closed _ _ p1 p1
  have p4 : P (g 4) := e4 ▸ closed _ _ p2 p2
  have p8 : P (g 8) := e8 ▸ closed _ _ p4 p4
  have p3 : P (g 3) := by rw [← e3]; apply product; simp [pa,p1]
  have p6 : P (g 6) := e6 ▸ closed _ _ p3 p3
  have p5 : P (g 5) := by rw [← e5]; apply product; simp [pb,p1,p2,p3,p8,top]
  have p7 : P (g 7) := by rw [← e7]; apply product; simp [pb,pc,p1]
  have bin : ∀ j : Nat, 0 < j → j ≤ 9 → P (g j) := by
    intro j h k
    have hj : j=1 ∨ j=2 ∨ j=3 ∨ j=4 ∨ j=5 ∨ j=6 ∨ j=7 ∨ j=8 ∨ j=9 := by omega
    rcases hj with h|h|h|h|h|h|h|h|h <;> subst j <;> assumption
  have step : ∀ k : Nat, k ≤ 9 → P (synth mask k) := by
    intro k
    induction k with
    | zero => intro _; exact one
    | succ k ih =>
      intro hk
      have h := ih (by omega)
      rw [synth]
      split
      · exact closed _ _ h (bin _ (by omega) hk)
      · exact h
  have hs := synth_complete ⟨mask/2, by omega⟩
  change synth (2*(mask/2)+1) 9 = 2*(mask/2)+1 at hs
  rw [show 2*(mask/2)+1 = mask by omega] at hs
  exact hs ▸ step 9 (by decide)

/-- The pair Swan is selected by a strict comparison in ranks one to four. -/
theorem distinct_slopes (m w : Nat) (lo : 1 ≤ m) (hi : m ≤ 4) :
    (w ≤ m → 8*w < 9*m) ∧ (m < w → 9*m < 8*w) := by omega

/-- Both separations are sharp at the same exceptional pair (4,5).
Here w-m is the rank of the high transform. -/
theorem high_separation (m w : Nat) (lo : 1 ≤ m) (hi : m ≤ 4) (hw : m < w) :
    (m = 4 ∧ w = 5 ∧ w-m = 1) ∨
    (3*(w-m) ≥ m ∧ w ≤ 4*(w-m) ∧ 2*w < 9*(w-m) ∧
     7*(w-m) > w ∧ 8*(w-m) > m+w) := by omega

/-- Inverse candidate for a unit in the ten-digit group. -/
def inverse (x : Nat) : Nat :=
  let x2 := mul x x
  let x4 := mul x2 x2
  mul (mul x x2) (mul x4 (mul x4 x4))

def ratio (A : Nat) : Nat := mul (A ^^^ 16) (inverse (mul A (g 4)))

/-- In the exceptional arithmetic Tate sum, R=(A+T^4)/(A(1+T^4)).
The two signs have the same exponent and their product is positive. -/
theorem exceptional :
    ∀ i : Fin 16, let A := 2*i.val+1
                  let R := ratio A
                  mul (mul A (g 4)) R = A ^^^ 16 ∧ R % 32 = 1 ∧
                  (mul A (R ^^^ 1)).testBit 9 = A.testBit 1 ∧
                  R.testBit 5 = A.testBit 1 ∧
                  ((mul A (R ^^^ 1)).testBit 9 ^^ R.testBit 5) = false := by
  decide +kernel

/-- In characteristic two the numerator of -T x'/x selects odd powers. -/
def logarithmic (x : Nat) : Nat := mul (x &&& 682) (inverse x)

/-- On the split side P=A+T^7 and f=1+T^4 Q/P. The frame correction and
the change from f to g₄ have the same extra sign for all 128 choices. -/
theorem exceptional_split :
    ∀ i : Fin 16, ∀ j : Fin 8,
      let A := 2*i.val+1
      let Q := 2*j.val+1
      let P := A + 128
      let f := 1 ^^^ mul (16*Q) (inverse P)
      let R := mul f (inverse (g 4))
      let h := (mul P (logarithmic f)).testBit 9
      let p := (mul Q (logarithmic A)).testBit 5
      let k := (mul P (R ^^^ 1)).testBit 9
      R % 32 = 1 ∧ mul P (f ^^^ 1) = 16*Q ∧ mul R (g 4) = f ∧
      (h ^^ p) = (Q.testBit 1 ^^ A.testBit 1) ∧
      k = (Q.testBit 1 ^^ A.testBit 1) ∧ ((h ^^ p) ^^ k) = false := by
  decide +kernel

end BinaryLL.Nine
