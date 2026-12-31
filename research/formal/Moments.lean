import Std

/-!
Primitive character sums. The hypotheses on the two lists are closure under
translation, separation off their kernels, and the list sizes. There is no
hypothesis about vanishing sums. The coefficient laws used below hold in any
field, e.g. the complex numbers. Keeping just the laws used makes the proof
independent of an implementation of the complex field.
-/
namespace LocalMoments

class Scalars (C : Type) extends Zero C, One C, Add C, Mul C, Sub C where
  zeroAdd : ∀ a : C, 0 + a = a
  swapAdd : ∀ a b c : C, a + (b + c) = b + (a + c)
  assocAdd : ∀ a b c : C, a + (b + c) = a + b + c
  mulZero : ∀ a : C, a * 0 = 0
  distrib : ∀ a b c : C, a * (b + c) = a * b + a * c
  subCancel : ∀ a b : C, (a + b) - b = a
  fixed : ∀ a b : C, a ≠ 1 → a * b = b → b = 0

variable {G C : Type} [Scalars C]

def total : List C → C
  | [] => 0
  | x :: xs => x + total xs

def mass (C : Type) [Scalars C] : Nat → C
  | 0 => 0
  | n+1 => 1 + mass C n

theorem reorder {xs ys : List C} (p : xs.Perm ys) : total xs = total ys := by
  induction p with
  | nil => rfl
  | cons x _ ih => simp only [total, ih]
  | swap x y xs => exact Scalars.swapAdd y x (total xs)
  | trans _ _ ih ik => exact ih.trans ik

theorem total_append (xs ys : List C) : total (xs ++ ys) = total xs + total ys := by
  induction xs with
  | nil => exact (Scalars.zeroAdd _).symm
  | cons x xs ih => simp only [List.cons_append, total, ih, Scalars.assocAdd]

def evaluate (l : List (G → C)) (g : G) := total (l.map (fun f => f g))

theorem slide (l : List (G → C)) (a : G → C) (g : G) :
    evaluate (l.map (fun f x => a x * f x)) g = a g * evaluate l g := by
  induction l with
  | nil => exact (Scalars.mulZero _).symm
  | cons f l ih =>
    change a g * f g + evaluate (l.map (fun u x => a x * u x)) g =
      a g * (f g + evaluate l g)
    rw [ih, Scalars.distrib]

theorem all_one (l : List (G → C)) (g : G) (h : ∀ f ∈ l, f g = 1) :
    evaluate l g = mass C l.length := by
  induction l with
  | nil => rfl
  | cons f l ih =>
    obtain ⟨hf,ht⟩ := List.forall_mem_cons.mp h
    change f g + evaluate l g = 1 + mass C l.length
    rw [hf, ih ht]

structure DualList (l : List (G → C)) (ker : G → Prop) : Prop where
  onKer : ∀ g, ker g → ∀ f ∈ l, f g = 1
  separate : ∀ g, ¬ ker g → ∃ a ∈ l, a g ≠ 1
  translate : ∀ a ∈ l, (l.map (fun f x => a x * f x)).Perm l

theorem orthogonality {l : List (G → C)} {ker : G → Prop} [DecidablePred ker]
    (h : DualList l ker) (g : G) :
    evaluate l g = if ker g then mass C l.length else 0 := by
  split
  next hg => exact all_one _ _ (h.onKer g hg)
  next hg =>
    obtain ⟨a, ha, hn⟩ := h.separate g hg
    apply Scalars.fixed (a g) _ hn
    rw [← slide]
    exact reorder ((h.translate a ha).map (fun f => f g))

variable [One G] [Mul G]

def word {A : Type} [One A] [Mul A] : List A → A
  | [] => 1
  | x :: xs => x * word xs

def multiplicative (f : G → C) := f 1 = 1 ∧ ∀ x y, f (x * y) = f x * f y

theorem product_eval {f : G → C} (hf : multiplicative f) (xs : List G) :
    word (xs.map f) = f (word xs) := by
  induction xs with
  | nil => exact hf.1.symm
  | cons x xs ih => simp only [List.map_cons, word, ih, hf.2]

/-- A test word may repeat entries and use inverses as letters. -/
def joint (l : List (G → C)) (xs : List G) :=
  total (l.map (fun f => word (xs.map f)))

theorem joint_eval {l : List (G → C)} (h : ∀ f ∈ l, multiplicative f) (xs : List G) :
    joint l xs = evaluate l (word xs) := by
  unfold joint evaluate
  congr 1
  exact List.map_congr_left (fun _ hf => product_eval (h _ hf) xs)

/-- Primitive joint moment with prescribed order q^w and quotient order q^(w-1).
    'all' decomposes, up to arbitrary order, into primitive and inflated rows. -/
theorem primitive_moment [DecidableEq G] (lastLayer : G → Prop) [DecidablePred lastLayer]
    (prim inflated all : List (G → C)) (q w : Nat)
    (hsize : all.length = q^w) (hq : inflated.length = q^(w-1))
    (hperm : all.Perm (prim ++ inflated))
    (hfull : DualList all (fun g => g = 1))
    (hsmall : DualList inflated lastLayer)
    (hmul : ∀ f ∈ prim, multiplicative f) (xs : List G) :
    joint prim xs =
      (if word xs = 1 then mass C (q^w) else 0) -
      (if lastLayer (word xs) then mass C (q^(w-1)) else 0) := by
  rw [joint_eval hmul]
  have ha := orthogonality hfull (word xs)
  have hb := orthogonality hsmall (word xs)
  rw [hsize] at ha
  rw [hq] at hb
  have he : evaluate all (word xs) =
      evaluate prim (word xs) + evaluate inflated (word xs) := by
    unfold evaluate
    rw [reorder (hperm.map (fun f => f (word xs))), List.map_append, total_append]
  rw [← ha, ← hb, he, Scalars.subCancel]

#print axioms orthogonality
#print axioms product_eval
#print axioms primitive_moment
end LocalMoments

