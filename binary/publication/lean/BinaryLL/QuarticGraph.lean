import BinaryLL.Fourier

/-!
The ordinary matching rectangle reduces to a product of two signs
bilinear across the two source layers. No nondegeneracy is required.
The reduction from the filtered local integral is an external step.
-/

set_option autoImplicit false
namespace BinaryLL.QuarticGraph
open BinaryLL.Fourier

def origin (n : Nat) : Word n := fun _ => false

theorem nonnegative (n : Nat) (f : Word n → Int) (hf : ∀ x, 0 ≤ f x) :
    0 ≤ sum n f := by
  induction n with
  | zero => exact hf _
  | succ n ih =>
    rw [sum]
    exact Int.add_nonneg (ih _ (fun _ => hf _)) (ih _ (fun _ => hf _))

theorem zero_bound (n : Nat) (f : Word n → Int) (hf : ∀ x, 0 ≤ f x) :
    f (origin n) ≤ sum n f := by
  induction n with
  | zero => exact Int.le_refl _
  | succ n ih =>
    rw [sum]
    have h := ih (fun w => f (cons false w)) (fun _ => hf _)
    have e : cons false (origin n) = origin (n+1) := by
      funext i
      exact Fin.cases rfl (fun j => rfl) i
    rw [e] at h
    have q := nonnegative n (fun w => f (cons true w)) (fun _ => hf _)
    omega

def rectangle (r s : Nat) (P Q : Word r → Word s) : Int :=
  sum r (fun x => sum s (fun y => sign s (P x) y * sign s (Q x) y))

theorem exact_sum (r s : Nat) (P Q : Word r → Word s) :
    rectangle r s P Q = sum r (fun x => if P x = Q x then (2:Int)^s else 0) := by
  unfold rectangle
  apply congrArg (sum r)
  funext x
  exact orthogonal s (P x) (Q x)

theorem lower_bound (r s : Nat) (P Q : Word r → Word s)
    (hz : P (origin r) = Q (origin r)) :
    (2:Int)^s ≤ rectangle r s P Q := by
  have hp : 0 < (2:Int)^s := Int.pow_pos (by decide)
  rw [exact_sum]
  have h := zero_bound r (fun x => if P x = Q x then (2:Int)^s else 0)
    (by intro x; split <;> omega)
  simp only [hz, ↓reduceIte] at h
  exact h

theorem positive (r s : Nat) (P Q : Word r → Word s)
    (hz : P (origin r) = Q (origin r)) :
    0 < rectangle r s P Q :=
  Int.lt_of_lt_of_le (Int.pow_pos (by decide)) (lower_bound r s P Q hz)

/-- At close contact the two signs agree pointwise. -/
theorem close (s : Nat) (p y : Word s) : sign s p y * sign s p y = 1 := by
  rcases sign_cases s p y with h | h <;> rw [h] <;> decide

/-- The quarter cut allows linear increments below the old half cut.
All values are multiplied by four. -/
theorem quarter (x gap projected : Nat) (hx : 1 ≤ x)
    (hg : 2 ≤ gap) (hp : 2 ≤ projected) :
    2 < x+gap ∧ 4 < x+gap+projected := by omega

theorem line_quarter (x gap : Nat) (hx : 1 ≤ x) (hg : 3 ≤ gap) :
    4 ≤ x+gap ∧ 4 < x+gap+x := by omega

/-- Height variables in quarter units. The terminal grid is generated
by the displacement, and by the integral shift (=4). -/
theorem terminal (y a : Nat) (hy : y = 2 ∨ y = 3)
    (weak : y ≤ 2*a) (grid : y = 2 → a % 2 = 0) :
    2 ≤ a ∧ y < 2*a := by omega

end BinaryLL.QuarticGraph
