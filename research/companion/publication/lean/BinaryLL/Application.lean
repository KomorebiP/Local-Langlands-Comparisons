import BinaryLL.Descent
import BinaryLL.SwanThree
import BinaryLL.Octics

/-!
Conditional evaluation on the complete degree-eight inventory. The abstract
data are supplied in the paper by the calibration, norm and restriction
lemmas. These results do not assume an equality on the target rows.
-/
set_option autoImplicit false
namespace BinaryLL.Application
open Lean.Grind BinaryLL.Descent

variable {F : Type} [CommSemiring F]

structure Data (H : Jet.Unit6 → F) (R : Nat → F) where
  L : Layer F
  M : Layer F
  N : Layer F
  P : Layer F
  aux : Base L H 5
  step₁ : Step L M
  step₂ : Step M N
  step₃ : Step N P
  lift : Nat → P.G
  orbit : ∀ i ∈ Octics.masks,
    step₁.norm (step₂.norm (step₃.norm (lift i))) = aux.embed (Octics.low i)
  eighth_power : ∀ i ∈ Octics.masks, R i ^ (8 : Nat) = 1
  variation : ∀ i ∈ Octics.masks, P.value (lift i) = R i ^ (5 : Nat)

variable {H : Jet.Unit6 → F} {R : Nat → F}

theorem normalized_on_rows (h : Jet.Normalized H) (d : Data H R)
    {i j : Nat} (row : (i,j) ∈ Octics.rows) : R i = H (Octics.low i) := by
  have hm := ((Octics.row_iff i j).mp row).1
  exact recover_degree_eight h d.aux d.step₁ d.step₂ d.step₃ _ _
    (d.orbit i hm) _ (d.eighth_power i hm) (d.variation i hm)

/-- Simultaneous three-value readout, including a supplied exterior factor. -/
theorem all_7650 (h : Jet.Normalized H) (d : Data H R) (outside : Nat → Nat → F) :
    ∀ z ∈ Octics.rows, outside z.1 z.2 * R z.1 =
      outside z.1 z.2 * (H Jet.g₁ ^ (Octics.exponents z.1).1 *
      (H Jet.g₁ * H Jet.q) ^ (Octics.exponents z.1).2.1 *
      H Jet.g₅ ^ (Octics.exponents z.1).2.2) := by
  rintro ⟨i,j⟩ hz
  exact congrArg (outside i j * ·)
    ((normalized_on_rows h d hz).trans (Octics.probe_formula h i))

def lift4 (x : Quartic.Unit4) : Jet.Unit6 :=
  ⟨x.a,x.b,x.c,false,false⟩

theorem truncate (h : Jet.Normalized H) (k : Jet.KillsKernel 4 H)
    (x : Jet.Unit6) :
    H x = H (lift4 ⟨x.a,x.b,x.c⟩) := by
  let err : Jet.Unit6 := ⟨false,false,false,x.d,x.e ^^ (x.a && x.d)⟩
  have trivial : H err = 1 := by
    exact k err ⟨fun _ => rfl,fun _ => rfl,fun _ => rfl,by omega,by omega⟩
  have split : x = lift4 ⟨x.a,x.b,x.c⟩ * err := by
    obtain ⟨a,b,c,d,e⟩ := x
    cases a <;> cases b <;> cases c <;> cases d <;> cases e <;> rfl
  exact (congrArg H split).trans ((h.2 _ _).trans (by rw [trivial,Semiring.mul_one]))

theorem reduce4 (h : Jet.Normalized H) (k : Jet.KillsKernel 4 H) :
    Quartic.Normalized (fun x => H (lift4 x)) := by
  refine ⟨h.1, ?_⟩
  intro x y
  exact (truncate h k (lift4 x * lift4 y)).symm.trans (h.2 _ _)

/-- The determinant bit and one scalar probe suffice on the Swan-three layer. -/
theorem quadratic_swan_three (h : Jet.Normalized H) (k : Jet.KillsKernel 4 H)
    (d : Data H R) (e : Bool) (z : F) (zz : z*z = 1)
    (sec : H (lift4 SwanThree.g₂) = z ^ e.toNat) (top : H Jet.g₃ = z)
    {i j : Nat} (row : (i,j) ∈ Octics.rows) :
    H Jet.g₁ ^ (2 : Nat) = z ^ e.toNat ∧
    R i = H Jet.g₁ ^ (i.testBit 1).toNat *
       z ^ ((e && i.testBit 2) ^^ (i.testBit 3 ^^ (i.testBit 1 && i.testBit 2))).toNat := by
  have h4 := reduce4 h k
  refine ⟨SwanThree.square h4 e z sec, ?_⟩
  rw [normalized_on_rows h d row,truncate h k]
  exact SwanThree.readout h4 e z zz sec top _ _ _

end BinaryLL.Application
