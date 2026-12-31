import BinaryLL.Decoder
import BinaryLL.Minimal

/-!
The standard root does not reduce the worst-case probe count at rank eight.
In the coordinates g₁^i g₃^j g₅^k g₇^l, give the interrogator *all* possible
products, including nonregular ones. Both probes may use the standard root
and the second may depend on the first response.
-/
namespace BinaryLL.Optimal

open BinaryLL.Decoder

structure Probe where
  i : Nat
  j : Nat
  k : Nat
  l : Nat

def value (f : Family) (x : Probe) : Nat :=
  (x.i * f.p + x.j * f.q + x.k * (4 * f.b) + x.l * 4) % 8

def cube : List Family :=
  [⟨0,0,0,0,0⟩, ⟨0,0,0,0,4⟩, ⟨0,0,0,4,0⟩, ⟨0,0,0,4,4⟩,
   ⟨0,1,0,0,0⟩, ⟨0,1,0,0,4⟩, ⟨0,1,0,4,0⟩, ⟨0,1,0,4,4⟩]

theorem cube_spec :
    cube.Nodup ∧ cube.length = 8 ∧
    ∀ f ∈ cube, f.Valid ∧ Compatible f 0 ∧ 4 ∣ f.p ∧ 4 ∣ f.q := by
  refine ⟨by decide +kernel, rfl, ?_⟩
  simp [cube, Family.Valid, Compatible, invariant, Family.p, Family.q, Decoder.flip]

theorem binary (f : Family) (hf : f ∈ cube) (x : Probe) :
    value f x = 0 ∨ value f x = 4 := by
  obtain ⟨_,_,hp,hq⟩ := cube_spec.2.2 f hf
  have a := Nat.dvd_mul_left_of_dvd hp x.i
  have b := Nat.dvd_mul_left_of_dvd hq x.j
  have c : 4 ∣ x.k * (4 * f.b) :=
    Nat.dvd_mul_left_of_dvd (Nat.dvd_mul_right 4 f.b) x.k
  have d : 4 ∣ x.l * 4 := Nat.dvd_mul_left 4 x.l
  unfold value
  omega

def transcript (first : Nat → Probe) (second : Nat → Nat → Probe)
    (w : Nat) (f : Family) : Nat × Nat :=
  let v := value f (first w)
  (v, value f (second w v))

/-- Even on input root exponent zero, two adaptive probes do not separate. -/
theorem two_with_root_fail (first : Nat → Probe) (second : Nat → Nat → Probe) :
    ¬ (∀ w f g, f.Valid → g.Valid → Compatible f w → Compatible g w →
        transcript first second w f = transcript first second w g → f = g) := by
  intro separates
  have nd := Minimal.image_nodup cube (transcript first second 0) cube_spec.1
    (fun f hf g hg => separates 0 f g (cube_spec.2.2 f hf).1 (cube_spec.2.2 g hg).1
      (cube_spec.2.2 f hf).2.1 (cube_spec.2.2 g hg).2.1)
  have hs : cube.map (transcript first second 0) ⊆ [(0,0), (0,4), (4,0), (4,4)] := by
    intro v hv
    obtain ⟨f,hf,rfl⟩ := List.mem_map.mp hv
    have h1 := binary f hf (first 0)
    have h2 := binary f hf (second 0 (value f (first 0)))
    unfold transcript
    dsimp only
    rcases h1 with a | a <;> rcases h2 with b | b <;> rw [b,a] <;> decide
  have le := nd.length_le_of_subset hs
  rw [List.length_map, cube_spec.2.1] at le
  exact (by decide : ¬ 8 ≤ [(0,0), (0,4), (4,0), (4,4)].length) le

end BinaryLL.Optimal
