import Generation

/-!
Two extra binary coefficients from the same probes. See Section 18.
Agree n compares degrees strictly below n. A character comparison on
G_J therefore uses n = J + 1. We work on units, without division.
-/
namespace LongProbes
open BinaryLL.Generation

def add (x y : Series) : Series := fun i => x i ^^ y i

theorem shift_sum (a : Nat) (x y : Series) :
    shift a (add x y) = add (shift a x) (shift a y) := by
  funext i
  simp only [shift, add]
  split <;> simp

theorem shifts (a b : Nat) (x : Series) :
    shift a (shift b x) = shift (a+b) x := by
  funext i
  simp only [shift]
  by_cases h : a+b ≤ i
  · simp [h, show a ≤ i by omega, show b ≤ i-a by omega, Nat.sub_sub]
  · simp [h]
    intro _ _; omega

theorem tri_poly (a b : Nat) (x : Series) :
    tri a b x = add (add x (shift a x)) (shift b x) := rfl

theorem bin_poly (a : Nat) (x : Series) :
    bin a x = add x (shift a x) := rfl

theorem commute (a b c d : Nat) (x : Series) :
    tri a b (tri c d x) = tri c d (tri a b x) := by
  simp only [tri_poly,shift_sum,shifts,Nat.add_comm c a,Nat.add_comm c b,
    Nat.add_comm d a,Nat.add_comm d b]
  funext i
  simp only [add]
  simp only [Bool.xor_assoc, Bool.xor_left_comm]

theorem square (a b : Nat) (x : Series) :
    bin b (bin a (bin b (bin a x))) =
      add (tri a b (tri a b x)) (shift (a+b+(a+b)) x) := by
  have h (y : Series) : bin b (bin a y) = add (tri a b y) (shift (a+b) y) :=
    funext (fun i => cross a b i y)
  simp only [h,tri_poly,shift_sum,shifts,
    Nat.add_comm (a+b) a, Nat.add_comm (a+b) b]
  funext i
  simp only [add]
  simp [Bool.xor_left_comm]

theorem small3 (x : Series) :
    bin 2 (tri 1 3 (tri 2 3 x)) =
      add (bin 1 x) (add (shift 7 x) (shift 8 x)) := by
  simp only [tri_poly,bin_poly,shift_sum,shifts,Nat.reduceAdd]
  funext i
  simp [add, Bool.xor_left_comm]

theorem small4 (x : Series) :
    bin 2 (tri 1 3 (tri 1 4 x)) =
      add (tri 3 4 x) (shift 9 x) := by
  simp only [tri_poly,bin_poly,shift_sum,shifts,Nat.reduceAdd]
  funext i
  simp [add, Bool.xor_left_comm]

set_option maxHeartbeats 900000 in
theorem small6 (x : Series) :
    tri 1 2 (tri 4 5 (tri 3 6 x)) =
      add (bin 1 (bin 2 (bin 5 x))) (shift 13 x) := by
  simp only [tri_poly,bin_poly,shift_sum,shifts,Nat.reduceAdd]
  funext i
  simp [add, Bool.xor_left_comm]
end LongProbes