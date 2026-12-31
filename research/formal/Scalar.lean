import Std

/-!
The scalar branch of Section 19. A row in the domain is indexed either
by a nonscalar row or by a lower row before twisting. The test on the
second branch absorbs the scalar twist. The Swan number after undoing
the twist separates the two images.
-/
namespace LocalScalar

-- Exponents of characters of the order-15 residue group.
-- Orbit length four is equivalent to not being fixed by the square.
def exponent (i j : Nat) : Nat := ((2^(i+1)-1) * 2^j) % 15

theorem covers : ∀ e : Fin 15, (4*e.val % 15 ≠ e.val) ↔
    ∃ i : Fin 3, ∃ j : Fin 4, exponent i.val j.val = e.val := by
  decide

theorem distinct : ∀ i k : Fin 3, ∀ j l : Fin 4,
    exponent i.val j.val = exponent k.val l.val → i = k ∧ j = l := by
  decide

variable {N L S T C : Type}

def partner (high : N → S) (low : L → S) (tw : S → S) : Sum N L → S
  | .inl n => high n
  | .inr l => tw (low l)

theorem separate (high : N → S) (low : L → S) (tw undo : S → S)
    (depth : S → Nat)
    (left : ∀ l, undo (tw (low l)) = low l)
    (above : ∀ n, depth (undo (high n)) = 8)
    (below : ∀ l, depth (low l) < 8)
    (ih : ∀ a b, high a = high b → a = b)
    (il : ∀ a b, low a = low b → a = b)
    (x y : Sum N L) (eq : partner high low tw x = partner high low tw y) :
    x = y := by
  have disjoint (n : N) (l : L) (h : high n = tw (low l)) : False := by
    have e := above n
    rw [h, left] at e
    exact (Nat.ne_of_lt (below l)) e
  cases x <;> cases y <;> simp only [partner] at eq
  · exact congrArg Sum.inl (ih _ _ eq)
  · exact False.elim (disjoint _ _ eq)
  · exact False.elim (disjoint _ _ eq.symm)
  · have e := congrArg undo eq
    rw [left, left] at e
    exact congrArg Sum.inr (il _ _ e)

theorem factors (high : N → S) (low : L → S) (tw : S → S)
    (move : T → T) (split : S → T → C) (arith : Sum N L → T → C)
    (base : L → T → C)
    (nonscalar : ∀ n t, arith (.inl n) t = split (high n) t)
    (scalar : ∀ l t, arith (.inr l) t = base l (move t))
    (test : ∀ l t, base l t = split (low l) t)
    (rule : ∀ s t, split (tw s) t = split s (move t))
    (x : Sum N L) (t : T) : arith x t = split (partner high low tw x) t := by
  cases x with
  | inl n => exact nonscalar n t
  | inr l => simp only [partner, scalar, test, rule]

#print axioms covers
#print axioms distinct
#print axioms separate
#print axioms factors
end LocalScalar
