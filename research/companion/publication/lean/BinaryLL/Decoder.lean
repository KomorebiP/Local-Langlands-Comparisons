import Std

/-!
# Rank eight, Swan seven. Decoding three level-one probes

All angles are **exponents**. The two type parameters U,V and the three
quotients use eighth roots, while the centered standard root uses 64th
roots. We work with raw natural numbers, so the correctness statements
also describe rejection of out-of-range inputs.

The local input is the type formula of S7-matrix §1 and the multiplicative
character formula of S7-upper §5. See 'of_character' for the precise
hypotheses used from the second formula. There are no table lookups.
-/

namespace BinaryLL.Decoder

structure Family where
  a : Nat
  b : Nat
  c : Nat
  u : Nat
  v : Nat
  deriving Repr, DecidableEq

structure Probes where
  h3 : Nat
  h7 : Nat
  h11 : Nat
  deriving Repr, DecidableEq

/-- The last two conditions say U^4 = (-1)^c and V^2 = (-1)^a. -/
def Family.Valid (f : Family) : Prop :=
  f.a < 2 ∧ f.b < 2 ∧ f.c < 2 ∧ f.u < 8 ∧ f.v < 8 ∧
  f.u % 2 = f.c ∧ f.v % 4 = 2 * f.a

/-- Exponent of the inverse parameter times a sign. -/
def flip (s x : Nat) := (8 + 4 * s - x) % 8

/-- Recover the other summand from a sum in Z/8. -/
def diff (x y : Nat) := (8 + x - y) % 8

/-- Exponent of the inverse product, with enough padding to avoid truncation. -/
def negSum (s x : Nat) := (40 - (s + x)) % 8

theorem flip_twice (s x : Nat) (hx : x < 8) : flip s (flip s x) = x := by
  unfold flip
  omega

theorem flip_parity (s x : Nat) (hx : x < 8) : flip s x % 2 = x % 2 := by
  unfold flip
  omega

theorem flip_even (s x : Nat) (hx : x < 8) (he : x % 2 = 0) :
    flip s x % 4 = x % 4 := by
  unfold flip
  omega

theorem sum_diff (x y : Nat) (hx : x < 8) (hy : y < 8) :
    (y + diff x y) % 8 = x := by
  unfold diff
  omega

theorem diff_sum (x y : Nat) (hx : x < 8) (hy : y < 8) :
    diff ((x + y) % 8) x = y := by
  unfold diff
  omega

theorem negSum_twice (s x : Nat) (hs : s ≤ 28) (hx : x < 8) :
    negSum s (negSum s x) = x := by
  unfold negSum
  omega

def Family.p (f : Family) := flip (1 + f.a + f.b + f.c) f.u
def Family.q (f : Family) := flip f.a f.v

def encode (f : Family) : Probes :=
  ⟨f.p, diff f.q f.p, negSum (3 * f.p + f.q) (4 * f.b)⟩

def Probes.q (h : Probes) := (h.h3 + h.h7) % 8
def Probes.digit (h : Probes) := negSum (3 * h.h3 + h.q) h.h11

def Probes.Valid (h : Probes) : Prop :=
  h.h3 < 8 ∧ h.h7 < 8 ∧ h.h11 < 8 ∧ h.q % 2 = 0 ∧ h.digit % 4 = 0

instance (h : Probes) : Decidable h.Valid := by
  unfold Probes.Valid
  infer_instance

def recover (h : Probes) : Family :=
  let a := (h.q / 2) % 2
  let b := h.digit / 4
  let c := h.h3 % 2
  ⟨a, b, c, flip (1 + a + b + c) h.h3, flip a h.q⟩

def decode (h : Probes) : Option Family :=
  if h.Valid then some (recover h) else none

theorem p_lt (f : Family) : f.p < 8 := Nat.mod_lt _ (by decide)
theorem q_lt (f : Family) : f.q < 8 := Nat.mod_lt _ (by decide)
theorem qSum_lt (h : Probes) : h.q < 8 := Nat.mod_lt _ (by decide)
theorem digit_lt (h : Probes) : h.digit < 8 := Nat.mod_lt _ (by decide)

theorem q_encode (f : Family) : (encode f).q = f.q :=
  sum_diff f.q f.p (q_lt f) (p_lt f)

theorem digit_encode (f : Family) (hf : f.Valid) : (encode f).digit = 4 * f.b := by
  have hp := p_lt f
  have hq := q_lt f
  unfold Family.Valid at hf
  unfold Probes.digit
  rw [q_encode]
  exact negSum_twice _ _ (by change 3 * f.p + f.q ≤ 28; omega) (by omega)

theorem q_mod_four (f : Family) (hf : f.Valid) : f.q % 4 = 2 * f.a := by
  unfold Family.Valid at hf
  unfold Family.q
  rw [flip_even _ _ (by omega) (by omega)]
  omega

theorem encode_valid (f : Family) (hf : f.Valid) : (encode f).Valid := by
  have hq := q_mod_four f hf
  unfold Probes.Valid
  rw [q_encode, digit_encode f hf]
  exact ⟨p_lt f, Nat.mod_lt _ (by decide), Nat.mod_lt _ (by decide),
    by omega, by omega⟩

theorem recover_encode (f : Family) (hf : f.Valid) : recover (encode f) = f := by
  have hq := q_mod_four f hf
  have hs : f.p % 2 = f.c := (flip_parity _ _ hf.2.2.2.1).trans hf.2.2.2.2.2.1
  unfold recover
  rw [q_encode, digit_encode f hf]
  unfold Family.Valid at hf
  have ha : (f.q / 2) % 2 = f.a := by omega
  have hb : 4 * f.b / 4 = f.b := by omega
  simp only [ha, hb, show (encode f).h3 = f.p from rfl, hs]
  unfold Family.p Family.q
  rw [flip_twice _ _ (by omega), flip_twice _ _ (by omega)]

theorem recover_valid (h : Probes) (hh : h.Valid) : (recover h).Valid := by
  have hd := digit_lt h
  have hq := qSum_lt h
  unfold Probes.Valid at hh
  unfold Family.Valid
  dsimp only [recover]
  rw [flip_parity _ _ (by omega), flip_even _ _ hq (by omega)]
  exact ⟨by omega, by omega, by omega, Nat.mod_lt _ (by decide),
    Nat.mod_lt _ (by decide), rfl, by omega⟩

theorem encode_recover (h : Probes) (hh : h.Valid) : encode (recover h) = h := by
  have hd := digit_lt h
  have hq := qSum_lt h
  unfold Probes.Valid at hh
  have hp : (recover h).p = h.h3 := flip_twice _ _ hh.1
  have hq' : (recover h).q = h.q := flip_twice _ _ hq
  have hb : 4 * (recover h).b = h.digit := by dsimp [recover]; omega
  have h7 : diff h.q h.h3 = h.h7 := diff_sum _ _ hh.1 hh.2.1
  have h11 : negSum (3 * h.h3 + h.q) h.digit = h.h11 :=
    negSum_twice _ _ (by omega) hh.2.2.1
  unfold encode
  rw [hp, hq', hb, h7, h11]

/-- Soundness and completeness for arbitrary natural exponents. -/
theorem decode_iff (h : Probes) (f : Family) :
    decode h = some f ↔ f.Valid ∧ encode f = h := by
  constructor
  · intro he
    unfold decode at he
    split at he
    · rename_i hv
      cases he
      exact ⟨recover_valid h hv, encode_recover h hv⟩
    · contradiction
  · rintro ⟨hv, rfl⟩
    simp [decode, encode_valid f hv, recover_encode f hv]

theorem encode_injective (f g : Family) (hf : f.Valid) (hg : g.Valid)
    (h : encode f = encode g) : f = g := by
  exact (recover_encode f hf).symm.trans ((congrArg recover h).trans (recover_encode g hg))

theorem rejection_iff (h : Probes) :
    decode h = none ↔ ¬ ∃ f : Family, f.Valid ∧ encode f = h := by
  simp only [← decode_iff]
  cases decode h <;> simp

/-! ## Standard-root compatibility and centered lifts -/

/-- The right side exponent in W^8 = U^(-(a+2b)) V^(-ε). -/
def invariant (f : Family) : Nat :=
  (32 - ((f.a + 2 * f.b) * f.u + ((f.c + f.a * f.b) % 2) * f.v)) % 8

theorem invariant_lt (f : Family) : invariant f < 8 := Nat.mod_lt _ (by decide)

theorem invariant_equation (f : Family) (hf : f.Valid) :
    (invariant f + (f.a + 2 * f.b) * f.u +
      ((f.c + f.a * f.b) % 2) * f.v) % 8 = 0 := by
  unfold Family.Valid at hf
  have hu : (f.a + 2 * f.b) * f.u ≤ 3 * 7 :=
    Nat.mul_le_mul (by omega) (by omega)
  have hv : ((f.c + f.a * f.b) % 2) * f.v ≤ 1 * 7 :=
    Nat.mul_le_mul (by omega) (by omega)
  unfold invariant
  omega

/-- The j-th unramified twist by an eighth root multiplies W by its seventh power. -/
def root (f : Family) (j : Nat) := (invariant f + 56 * j) % 64

/-- This choice of base lift has exponent in 0,...,7. -/
def shift (w : Nat) := (7 * (w / 8)) % 8

def Compatible (f : Family) (w : Nat) : Prop :=
  w < 64 ∧ w % 8 = invariant f

instance (f : Family) (w : Nat) : Decidable (Compatible f w) := by
  unfold Compatible
  infer_instance

theorem root_compatible (f : Family) (j : Nat) : Compatible f (root f j) := by
  have hi := invariant_lt f
  unfold Compatible root
  omega

theorem shift_root (f : Family) (j : Nat) (hj : j < 8) : shift (root f j) = j := by
  have hi := invariant_lt f
  unfold shift root
  omega

theorem root_shift (f : Family) (w : Nat) (hw : Compatible f w) :
    root f (shift w) = w := by
  unfold Compatible at hw
  unfold root shift
  omega

theorem compatible_iff (f : Family) (w : Nat) :
    Compatible f w ↔ ∃ j : Nat, j < 8 ∧ root f j = w := by
  constructor
  · intro hw
    exact ⟨shift w, Nat.mod_lt _ (by decide), root_shift f w hw⟩
  · rintro ⟨j, _, rfl⟩
    exact root_compatible f j

def decodeCentered (h : Probes) (w : Nat) : Option (Family × Nat) :=
  match decode h with
  | none => none
  | some f => if Compatible f w then some (f, shift w) else none

theorem decodeCentered_iff (h : Probes) (w : Nat) (f : Family) (j : Nat) :
    decodeCentered h w = some (f, j) ↔
      f.Valid ∧ j < 8 ∧ encode f = h ∧ root f j = w := by
  constructor
  · intro he
    unfold decodeCentered at he
    cases hm : decode h with
    | none => rw [hm] at he; contradiction
    | some g =>
      rw [hm] at he
      dsimp at he
      split at he
      · rename_i hw
        cases he
        have hf := (decode_iff h f).mp hm
        exact ⟨hf.1, Nat.mod_lt _ (by decide), hf.2, root_shift f w hw⟩
      · contradiction
  · rintro ⟨hf, hj, rfl, rfl⟩
    have he := (decode_iff (encode f) f).mpr ⟨hf, rfl⟩
    simp [decodeCentered, he, root_compatible, shift_root f j hj]

theorem centered_injective (f g : Family) (i j : Nat)
    (hf : f.Valid) (hg : g.Valid) (hi : i < 8) (hj : j < 8)
    (hp : encode f = encode g) (hw : root f i = root g j) : f = g ∧ i = j :=
  ⟨encode_injective f g hf hg hp,
    (shift_root f i hi).symm.trans ((congrArg shift hw).trans (shift_root g j hj))⟩

/-! ## Explicit enumeration without a finite table -/

/-- An internal ordering of the families by u, then b, then v/2.
This is independent of the ordering or names in the CSV. -/
def index (f : Family) := f.u + 8 * f.b + 16 * (f.v / 2)

def family (i : Nat) : Family :=
  ⟨(i / 16) % 2, (i / 8) % 2, i % 2, i % 8, 2 * (i / 16)⟩

theorem index_lt (f : Family) (hf : f.Valid) : index f < 64 := by
  unfold Family.Valid at hf
  unfold index
  omega

theorem family_valid (i : Nat) (hi : i < 64) : (family i).Valid := by
  unfold Family.Valid
  dsimp only [family]
  exact ⟨by omega, by omega, by omega, by omega, by omega, by omega, by omega⟩

theorem index_family (i : Nat) : index (family i) = i := by
  dsimp only [index, family]
  omega

theorem family_index (f : Family) (hf : f.Valid) : family (index f) = f := by
  cases f with
  | mk a b c u v =>
    dsimp only [Family.Valid] at hf
    dsimp only [family, index]
    congr 1 <;> omega

theorem index_probes (i : Nat) (hi : i < 64) :
    index (recover (encode (family i))) = i := by
  rw [recover_encode _ (family_valid i hi), index_family i]

theorem probes_index (h : Probes) (hv : h.Valid) :
    encode (family (index (recover h))) = h := by
  rw [family_index _ (recover_valid h hv), encode_recover h hv]

def centeredIndex (f : Family) (j : Nat) := 8 * index f + j

def centeredData (i : Nat) : Probes × Nat :=
  (encode (family (i / 8)), root (family (i / 8)) (i % 8))

theorem centeredIndex_lt (f : Family) (j : Nat) (hf : f.Valid) (hj : j < 8) :
    centeredIndex f j < 512 := by
  have := index_lt f hf
  unfold centeredIndex
  omega

theorem centeredData_index (f : Family) (j : Nat) (hf : f.Valid) (hj : j < 8) :
    centeredData (centeredIndex f j) = (encode f, root f j) := by
  have hq : centeredIndex f j / 8 = index f := by unfold centeredIndex; omega
  have hr : centeredIndex f j % 8 = j := by unfold centeredIndex; omega
  unfold centeredData
  rw [hq, hr, family_index f hf]

theorem decode_all_512 (i : Nat) (hi : i < 512) :
    (decodeCentered (centeredData i).1 (centeredData i).2).map
      (fun z => centeredIndex z.1 z.2) = some i := by
  have hv := family_valid (i / 8) (by omega)
  have he := (decodeCentered_iff (centeredData i).1 (centeredData i).2
      (family (i / 8)) (i % 8)).mpr ⟨hv, by omega, rfl, rfl⟩
  rw [he]
  dsimp [centeredIndex]
  rw [index_family]
  congr 1
  omega

/-- A centered input is accepted exactly when it occurs in the 512-element list. -/
theorem centered_image (h : Probes) (w : Nat) :
    (∃ f j, decodeCentered h w = some (f, j)) ↔
      ∃ i, i < 512 ∧ centeredData i = (h, w) := by
  constructor
  · rintro ⟨f, j, hd⟩
    obtain ⟨hf, hj, rfl, rfl⟩ := (decodeCentered_iff _ _ _ _).mp hd
    exact ⟨centeredIndex f j, centeredIndex_lt f j hf hj, centeredData_index f j hf hj⟩
  · rintro ⟨i, hi, hd⟩
    have hh : (centeredData i).1 = h := congrArg Prod.fst hd
    have hw : (centeredData i).2 = w := congrArg Prod.snd hd
    refine ⟨family (i / 8), i % 8, (decodeCentered_iff _ _ _ _).mpr ?_⟩
    exact ⟨family_valid _ (by omega), by omega, hh, hw⟩

theorem centeredData_injective (i j : Nat) (hi : i < 512) (hj : j < 512)
    (he : centeredData i = centeredData j) : i = j := by
  have hd := decode_all_512 i hi
  rw [he, decode_all_512 j hj] at hd
  exact (Option.some.inj hd).symm

/-! ## Reading the probe polynomials

An eight-bit mask z represents the polynomial with those coefficients,
least significant bit first. Multiplication by 1+T^j modulo T^8 is an
exclusive-or with a shifted copy, keeping only the eight low bits.
-/

def mulGen (z j : Nat) : Nat := (z ^^^ (z <<< j)) % 256

theorem probe_products :
    mulGen 7 1 = 9 ∧
    mulGen (mulGen (mulGen (mulGen (mulGen 11 1) 1) 1) 3) 5 = 1 := by
  decide +kernel

/-- Only the generator instances of the multiplicative character law
and the three displayed type evaluations in S7-upper (4) are needed. -/
structure CharacterAt (f : Family) (H : Nat → Nat) : Prop where
  unit : H 1 = 0
  bound : ∀ z, z < 256 → z % 2 = 1 → H z < 8
  mul : ∀ z j, z < 256 → z % 2 = 1 → 1 ≤ j → j < 8 →
    H (mulGen z j) = (H z + H (1 + 2 ^ j)) % 8
  one : H 3 = f.p
  three : H 9 = f.q
  five : H 33 = 4 * f.b

def samples (H : Nat → Nat) : Probes := ⟨H 3, H 7, H 11⟩

theorem of_character (f : Family) (H : Nat → Nat) (hc : CharacterAt f H) :
    samples H = encode f := by
  have h3 := hc.one
  have h9 := hc.three
  have h33 := hc.five
  have h1 := hc.unit
  have h7 := hc.bound 7 (by decide) (by decide)
  have h11 := hc.bound 11 (by decide) (by decide)
  have hp := p_lt f
  have hq := q_lt f
  have hb := hc.bound 33 (by decide) (by decide)
  have e7 : H 9 = (H 7 + H 3) % 8 :=
    hc.mul 7 1 (by decide) (by decide) (by decide) (by decide)
  have e11 : H 29 = (H 11 + H 3) % 8 :=
    hc.mul 11 1 (by decide) (by decide) (by decide) (by decide)
  have e29 : H 39 = (H 29 + H 3) % 8 :=
    hc.mul 29 1 (by decide) (by decide) (by decide) (by decide)
  have e39 : H 105 = (H 39 + H 3) % 8 :=
    hc.mul 39 1 (by decide) (by decide) (by decide) (by decide)
  have e105 : H 33 = (H 105 + H 9) % 8 :=
    hc.mul 105 3 (by decide) (by decide) (by decide) (by decide)
  have e33 : H 1 = (H 33 + H 33) % 8 :=
    hc.mul 33 5 (by decide) (by decide) (by decide) (by decide)
  have q7 : H 7 = diff f.q f.p := by unfold diff; omega
  have q11 : H 11 = negSum (3 * f.p + f.q) (4 * f.b) := by unfold negSum; omega
  unfold samples encode
  rw [h3, q7, q11]

theorem decode_character (f : Family) (H : Nat → Nat) (hf : f.Valid)
    (hc : CharacterAt f H) : decode (samples H) = some f :=
  (decode_iff _ _).mpr ⟨hf, (of_character f H hc).symm⟩

theorem decode_character_centered (f : Family) (H : Nat → Nat) (j : Nat)
    (hf : f.Valid) (hc : CharacterAt f H) (hj : j < 8) :
    decodeCentered (samples H) (root f j) = some (f, j) :=
  (decodeCentered_iff _ _ _ _).mpr ⟨hf, hj, (of_character f H hc).symm, rfl⟩

/-! ## Standard-root exponent from the low polynomial

For A = 1+aT+bT²+cT³, the standard formula in S7-reciprocity §4
uses H(A). Here we identify it with the type invariant, using also
the primitive last-generator value H(1+T⁷) = 4.
-/

def lowMask (f : Family) := 1 + 2 * f.a + 4 * f.b + 8 * f.c

theorem standard_character (f : Family) (H : Nat → Nat) (hf : f.Valid)
    (hc : CharacterAt f H) (last : H 129 = 4) :
    H (lowMask f) = invariant f := by
  have probes := of_character f H hc
  have h1 := hc.unit
  have h3 := hc.one
  have h5 : H 5 = (H 3 + H 3) % 8 :=
    hc.mul 3 1 (by decide) (by decide) (by decide) (by decide)
  have h7 : H 7 = diff f.q f.p := congrArg Probes.h7 probes
  have h9 := hc.three
  have h11 : H 11 = negSum (3 * f.p + f.q) (4 * f.b) :=
    congrArg Probes.h11 probes
  have h15 : H 15 = (H 5 + H 3) % 8 :=
    hc.mul 5 1 (by decide) (by decide) (by decide) (by decide)
  have h45 : H 45 = (H 5 + H 9) % 8 :=
    hc.mul 5 3 (by decide) (by decide) (by decide) (by decide)
  have h141 : H 141 = (H 45 + H 33) % 8 :=
    hc.mul 45 5 (by decide) (by decide) (by decide) (by decide)
  have h13 : H 13 = (H 141 + H 129) % 8 :=
    hc.mul 141 7 (by decide) (by decide) (by decide) (by decide)
  rw [h141, h45, hc.five, last] at h13
  rw [h5] at h15 h13
  rw [h3] at h5 h15 h13
  rw [h9] at h13
  unfold Family.Valid at hf
  have ha : f.a = 0 ∨ f.a = 1 := by omega
  have hb : f.b = 0 ∨ f.b = 1 := by omega
  have hd : f.c = 0 ∨ f.c = 1 := by omega
  unfold lowMask
  rcases ha with ha | ha <;> rcases hb with hb | hb <;> rcases hd with hd | hd <;>
    simp [ha, hb, hd] <;>
    simp only [h1, h3, h5, h7, h9, h11, h13, h15] <;>
    simp [invariant, Family.p, Family.q, flip, diff, negSum, ha, hb, hd] <;> omega

/-- The optional standard-root input may come directly from W^8 = H(A).
The conclusion identifies the compatible unramified shift. -/
theorem decode_standard (f : Family) (H : Nat → Nat) (w : Nat)
    (hf : f.Valid) (hc : CharacterAt f H) (last : H 129 = 4)
    (hw : w < 64) (hs : w % 8 = H (lowMask f)) :
    decodeCentered (samples H) w = some (f, shift w) ∧
      shift w < 8 ∧ root f (shift w) = w := by
  have h := root_shift f w ⟨hw, hs.trans (standard_character f H hf hc last)⟩
  have hj : shift w < 8 := Nat.mod_lt _ (by decide)
  exact ⟨(decodeCentered_iff _ _ _ _).mpr ⟨hf, hj, (of_character f H hc).symm, h⟩,
    hj, h⟩

theorem probes_image (h : Probes) :
    h.Valid ↔ ∃ i, i < 64 ∧ encode (family i) = h := by
  constructor
  · intro hv
    exact ⟨index (recover h), index_lt _ (recover_valid h hv), probes_index h hv⟩
  · rintro ⟨i, hi, rfl⟩
    exact encode_valid _ (family_valid i hi)

theorem probes_injective (i j : Nat) (hi : i < 64) (hj : j < 64)
    (he : encode (family i) = encode (family j)) : i = j := by
  have hd := index_probes i hi
  rw [he, index_probes j hj] at hd
  exact hd.symm

end BinaryLL.Decoder
