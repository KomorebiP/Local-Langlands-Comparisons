import BinaryLL.Twists

/-!
Finite Gaussian translation for the rank-one test of level two.
The two finite increment groups need not have the same cardinality.
The coefficient field is arbitrary. The local calculation must supply the
polarization laws, the matching values at the shifts and nonvanishing.
-/

set_option autoImplicit false
namespace BinaryLL.Gauss
open Lean.Grind BinaryLL.Twists

variable {X Y F : Type} [Field F]

/-- Sum with the linear phase obtained by polarizing at d. -/
def shifted (H : Increments X) (q : X → F) (B : X → X → F) (d : X) : F :=
  total H.elems (fun x => q x * B d x)

/-- Multiplying out uses only reindexing and the polarization identity at
the chosen shift. Neither a division nor a nonvanishing input is required. -/
theorem shift_product (H : Increments X) (q : X → F) (B : X → X → F) (d : X)
    (polar : ∀ x, q (H.add d x) = q d * q x * B d x) :
    q d * shifted H q B d = total H.elems q := by
  have step : ∀ x, q (H.add d x) = q d * (q x * B d x) := by
    intro x
    rw [polar, Semiring.mul_assoc]
  unfold shifted
  rw [← total_scale, ← funext step, ← total_map]
  exact total_perm (translation_perm H d) q

/-- Completion of the square with the shift written on the right. -/
theorem gaussian_shift (H : Increments X) (q : X → F) (B : X → X → F) (d : X)
    (comm : ∀ x, H.add d x = H.add x d)
    (polar : ∀ x, q (H.add x d) = q d * q x * B d x) (nz : q d ≠ 0) :
    shifted H q B d = total H.elems q / q d := by
  have h := shift_product H q B d (fun x => by rw [comm, polar])
  rw [← h, Field.div_eq_mul_inv, CommSemiring.mul_comm (q d),
    Semiring.mul_assoc, Field.mul_inv_cancel nz, Semiring.mul_one]

/-- The denominator alone must be nonzero. This already forces q(d) ≠ 0. -/
theorem shift_ratio (H : Increments X) (q : X → F) (B : X → X → F) (d : X)
    (polar : ∀ x, q (H.add d x) = q d * q x * B d x)
    (nz : total H.elems q ≠ 0) :
    shifted H q B d / total H.elems q = (q d)⁻¹ := by
  have h := shift_product H q B d polar
  have hd : q d ≠ 0 := by
    intro z
    rw [z, Semiring.zero_mul] at h
    exact nz h.symm
  have inv₁ := Field.mul_inv_cancel hd
  have inv₂ := Field.mul_inv_cancel nz
  rw [Field.div_eq_mul_inv]
  calc
    _ = ((q d)⁻¹ * (q d * shifted H q B d)) * (total H.elems q)⁻¹ := by
      rw [← Semiring.mul_assoc (q d)⁻¹, CommSemiring.mul_comm (q d)⁻¹ (q d),
        inv₁, Semiring.one_mul]
    _ = _ := by rw [h, Semiring.mul_assoc, inv₂, Semiring.mul_one]

/-- Matching only the two quadratic values suffices even before division. -/
theorem matched_cross (H : Increments X) (K : Increments Y)
    (q : X → F) (Q : Y → F) (B : X → X → F) (C : Y → Y → F) (d : X) (D : Y)
    (polar : ∀ x, q (H.add d x) = q d * q x * B d x)
    (polar' : ∀ y, Q (K.add D y) = Q D * Q y * C D y) (same : q d = Q D) :
    shifted H q B d * total K.elems Q = shifted K Q C D * total H.elems q := by
  rw [← shift_product H q B d polar, ← shift_product K Q C D polar', same]
  grind

/-- The normalized Gaussian ratios agree with no requirement that the
unshifted sums, polarizations or individual domains agree. -/
theorem matched_ratio (H : Increments X) (K : Increments Y)
    (q : X → F) (Q : Y → F) (B : X → X → F) (C : Y → Y → F) (d : X) (D : Y)
    (polar : ∀ x, q (H.add d x) = q d * q x * B d x)
    (polar' : ∀ y, Q (K.add D y) = Q D * Q y * C D y) (same : q d = Q D)
    (nz : total H.elems q ≠ 0) (nz' : total K.elems Q ≠ 0) :
    shifted H q B d / total H.elems q = shifted K Q C D / total K.elems Q := by
  rw [shift_ratio H q B d polar nz, shift_ratio K Q C D polar' nz', same]

end BinaryLL.Gauss

