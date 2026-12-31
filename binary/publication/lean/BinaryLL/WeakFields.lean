import Std

/-!
Swan nine. The additive polynomials for the weak inducing fields.
We check the coefficient recursion and the splitting degrees algebraically.
The interpretation of the coefficients by a Frobenius-stable digit space,
the trace pairing and the inducing character are external inputs.
-/

set_option autoImplicit false
namespace BinaryLL.WeakFields
open Lean.Grind
variable {F : Type} [Field F] [IsCharP F 2]

/-- Coefficients of an additive polynomial of degree eight, in descending order. -/
structure Coeff (F : Type) where
  a : F
  b : F
  c : F

def poly (s : Coeff F) (z : F) := z^8+s.a*z^4+s.b*z^2+s.c*z

/-- The equations for s=(s4,s2,s1) and Q=(A',B',C') with the
denominator cleared. -/
def matchesRoots (s Q : Coeff F) : Prop :=
  s.c*Q.c^8=1 ∧ s.c*Q.b^4=s.a ∧ s.c*Q.a^2=s.b

def l₁ (Q : Coeff F) (r : F) := r * Q.c
def l₂ (Q : Coeff F) (r : F) := r * Q.b + (l₁ Q r)^2
def l₄ (Q : Coeff F) (r : F) := r * Q.a + (l₂ Q r)^2
def aux (Q : Coeff F) (r z : F) :=
  l₁ Q r * z + l₂ Q r * z^2 + l₄ Q r * z^4

theorem coefficient_elimination (Q : Coeff F) (r : F) :
    (l₄ Q r)^2 = r^2*Q.a^2 + r^4*Q.b^4 + r^8*Q.c^8 := by
  unfold l₄ l₂ l₁
  grind

theorem root_residual (s Q : Coeff F) (hm : matchesRoots s Q) (r : F) :
    s.c * ((l₄ Q r)^2 + r) = poly s r := by
  obtain ⟨h₁,h₂,h₃⟩ := hm
  rw [coefficient_elimination]
  unfold poly
  grind

theorem last_coefficient (s Q : Coeff F) (hm : matchesRoots s Q) (r : F) :
    (l₄ Q r)^2 = r ↔ poly s r = 0 := by
  have h := root_residual s Q hm r
  have := hm.1
  grind

theorem recursion_residual (Q : Coeff F) (r z : F) :
    aux Q r z ^ 2 + aux Q r z =
      r * poly Q z + ((l₄ Q r)^2+r) * z^8 := by
  have h₁ : l₁ Q r = r*Q.c := rfl
  have h₂ : l₂ Q r = r*Q.b+(l₁ Q r)^2 := rfl
  have h₄ : l₄ Q r = r*Q.a+(l₂ Q r)^2 := rfl
  unfold aux poly
  grind

/-- The Artin–Schreier identity for every digit r in the root space. -/
theorem weak_identity (s Q : Coeff F) (hm : matchesRoots s Q)
    (r : F) (root : poly s r = 0) (z : F) :
    aux Q r z ^ 2 + aux Q r z = r * poly Q z := by
  rw [recursion_residual, (last_coefficient s Q hm r).mpr root]
  grind

theorem unique_coefficients (s Q R : Coeff F) (hQ : matchesRoots s Q)
    (hR : matchesRoots s R) : Q = R := by
  obtain ⟨h₁,h₂,h₃⟩ := hQ
  obtain ⟨g₁,g₂,g₃⟩ := hR
  have nz : s.c ≠ 0 := by grind
  have a : Q.a^2 = R.a^2 := by grind
  have b : Q.b^4 = R.b^4 := by grind
  have c : Q.c^8 = R.c^8 := by grind
  cases Q
  cases R
  congr 1 <;> grind

/-- Frobenius kernel, indexed by the two sign digits k,h. -/
def frobKernel (k h d : F) :=
  d+h*d^2+(k+1)*d^4+d^8+(k+1)*d^16+h*d^32+d^64

def translation (k h d r s t : F) :=
  d+(k+1)*(d^2+r)+h*(d^4+s)+d^8+t

theorem translation_eighth (k h d r s t : F) (hk : k^2=k) (hh : h^2=h)
    (hr : r^2=d) (hs : s^2=r) (ht : t^2=s) :
    (translation k h d r s t)^8 = frobKernel k h d := by
  unfold translation frobKernel
  have E : ∀ x y : F, (x+y)^8 = x^8+y^8 := by intros; grind
  have K : (k+1)^8 = k+1 := by grind
  have H : h^8 = h := by grind
  have R : r^8 = d^4 := by grind
  have S : s^8 = d^2 := by grind
  have T : t^8 = d := by grind
  rw [E, E, E, E, CommSemiring.mul_pow, CommSemiring.mul_pow, K, H, E, E, R, S, T]
  grind

theorem translation_kernel (k h d r s t : F) (hk : k^2=k) (hh : h^2=h)
    (hr : r^2=d) (hs : s^2=r) (ht : t^2=s) :
    translation k h d r s t = 0 ↔ frobKernel k h d = 0 := by
  rw [← translation_eighth k h d r s t hk hh hr hs ht]
  grind


def frobPoly (k h z : F) :=
  1+h*z+(k+1)*z^2+z^3+(k+1)*z^4+h*z^5+z^6

theorem factors (z : F) :
    frobPoly 0 0 z = (1+z+z^2)*(1+z+z^2+z^3+z^4) ∧
    frobPoly 1 0 z = 1+z^3+z^6 ∧
    frobPoly 1 1 z = (1+z+z^2)^3 := by
  unfold frobPoly
  grind

/-- Explicit polynomial quotients for degrees 15, 9 and 12. -/
theorem splitting_polynomials (z : F) :
    frobPoly 0 0 z * (1+z^2+z^3+z^6+z^7+z^9) = z^15-1 ∧
    frobPoly 1 0 z * (1+z^3) = z^9-1 ∧
    frobPoly 1 1 z * (1+z+z^2+z^4+z^5+z^6) = z^12-1 := by
  unfold frobPoly
  grind


def fr (x : F) : Nat → F
  | 0 => x
  | n+1 => (fr x n)^2

def op (k h : F) (f : Nat → F) (i : Nat) :=
  f i + h * f (i+1) + (k+1) * f (i+2) + f (i+3) +
    (k+1) * f (i+4) + h * f (i+5) + f (i+6)

theorem initial_operator (k h d : F) :
    op k h (fr d) 0 = frobKernel k h d := by
  simp only [op, fr, frobKernel]
  grind

theorem orbit_equation (k h d : F) (hk : k^2=k) (hh : h^2=h)
    (hd : frobKernel k h d = 0) (n : Nat) :
    op k h (fr d) n = 0 := by
  induction n with
  | zero => rw [initial_operator, hd]
  | succ n ih =>
    have e : op k h (fr d) (n+1) = (op k h (fr d) n)^2 := by
      unfold op
      have H (i : Nat) : fr d (n+1+i) = (fr d (n+i))^2 := by
        rw [Nat.add_right_comm]; rfl
      conv =>
        lhs
        rw [show fr d (n+1) = (fr d n)^2 by rfl, H 1, H 2, H 3, H 4, H 5, H 6]
      grind
    rw [e, ih]
    grind


theorem degree_fifteen (d : F) (hd : frobKernel 0 0 d = 0) :
    fr d 15 = d := by
  have h := orbit_equation 0 0 d (by grind) (by grind) hd
  let f := fr d
  have e : ∀ i, op 0 0 f i = 0 := h
  have p := e 0
  have q := e 2
  have r := e 3
  have s := e 6
  have t := e 7
  have u := e 9
  change f 15 = f 0
  simp only [op, Nat.reduceAdd] at p q r s t u
  clear h e hd
  grind

theorem degree_nine (d : F) (hd : frobKernel 1 0 d = 0) :
    fr d 9 = d := by
  let f := fr d
  have e : ∀ i, op 1 0 f i = 0 := orbit_equation 1 0 d (by grind) (by grind) hd
  have p := e 0
  have q := e 3
  change f 9 = f 0
  simp only [op, Nat.reduceAdd] at p q
  clear e hd
  grind

theorem degree_twelve (d : F) (hd : frobKernel 1 1 d = 0) :
    fr d 12 = d := by
  let f := fr d
  have e : ∀ i, op 1 1 f i = 0 := orbit_equation 1 1 d (by grind) (by grind) hd
  have p := e 0
  have q := e 1
  have r := e 2
  have s := e 4
  have t := e 5
  have u := e 6
  change f 12 = f 0
  simp only [op, Nat.reduceAdd] at p q r s t u
  clear e hd
  grind

omit [IsCharP F 2] in
theorem fr_add (d : F) (n m : Nat) : fr d (n+m) = fr (fr d n) m := by
  induction m with
  | zero => rfl
  | succ m ih =>
    rw [Nat.add_succ, fr, ih]
    rfl

omit [IsCharP F 2] in
theorem fourfold (d : F) (n : Nat) (hd : fr d n = d) : fr d (4*n) = d := by
  rw [show 4*n = n+n+(n+n) by omega, fr_add, fr_add d n n, hd, fr_add, hd, hd, hd]

/-- The three choices of n give a fourth power of the n-th Frobenius
that fixes every kernel digit. -/
theorem fourth_iterate (d : F) :
    (frobKernel 0 0 d = 0 → fr d (4*15) = d) ∧
    (frobKernel 1 0 d = 0 → fr d (4*9) = d) ∧
    (frobKernel 1 1 d = 0 → fr d (4*3) = d) :=
  ⟨fun h => fourfold d 15 (degree_fifteen d h),
   fun h => fourfold d 9 (degree_nine d h), degree_twelve d⟩

end BinaryLL.WeakFields

