import ProbeWords

/-!
The two extra coefficients in Section 18. A word is composed of
multiplications by 1 + T^a or 1 + T^a + T^c with degrees at most b.
An invariant may take values in any sort, including Prop.
-/
namespace LongProbes
open BinaryLL.Generation

variable {α : Sort _} {b : Nat} {f : Series → α}

structure Probes (b : Nat) (f : Series → α) : Prop where
  low : ∀ i, 0 < i → i ≤ b → ∀ x, f (bin i x) = f x
  pair : ∀ i j, 0 < i → 0 < j → i ≤ b → j ≤ b → ∀ x, f (tri i j x) = f x

structure Move (f : Series → α) (L : Series → Series) : Prop where
  inv : ∀ x, f (L x) = f x
  lead : ∀ j x y, Agree j x y → (L x j ^^ L y j) = (x j ^^ y j)

theorem Move.chain {L R : Series → Series} (l : Move f L) (r : Move f R) :
    Move f (fun x => L (R x)) := by
  constructor
  · intro x; rw [l.inv, r.inv]
  · intro j x y h
    rw [l.lead, r.lead j x y h]
    intro i hi
    have z := r.lead i x y (fun k hk => h k (by omega))
    simpa [h i hi] using z

theorem Probes.one (p : Probes b f) {a : Nat} (pos : 0 < a) (le : a ≤ b) :
    Move f (bin a) := by
  refine ⟨p.low a pos le, ?_⟩
  intro j x y h
  have eq : shift a x j = shift a y j := by
    unfold shift
    split
    · exact h _ (by omega)
    · rfl
  simp [bin,eq,Bool.xor_left_comm]
  exact Bool.xor_comm _ _

theorem Probes.two (p : Probes b f) {a c : Nat} (pa : 0 < a) (pc : 0 < c)
    (la : a ≤ b) (lc : c ≤ b) : Move f (tri a c) := by
  refine ⟨p.pair a c pa pc la lc, ?_⟩
  intro j x y h
  have eq (d : Nat) (pd : 0 < d) : shift d x j = shift d y j := by
    unfold shift
    split
    · exact h _ (by omega)
    · rfl
  simp [tri,eq a pa,eq c pc,Bool.xor_left_comm]
  exact Bool.xor_comm _ _

def Reads (n : Nat) (f : Series → α) :=
  ∀ x y, Agree n x y → f x = f y

-- Off the units one may always extend the invariant by a constant.
def Outside (f : Series → α) := ∀ x y, x 0 = false → y 0 = false → f x = f y

theorem shorten {L R : Series → Series} {j : Nat} (jp : 0 < j)
    (l : Move f L) (r : Move f R)
    (pivot : ∀ x i, i ≤ j → L x i = (R x i ^^ shift j x i))
    (other : Outside f) (h : Reads (j+1) f) : Reads j f := by
  intro x y agree
  have e := agree 0 jp
  cases hx : x 0 with
  | false => exact other x y hx (e.symm.trans hx)
  | true =>
    by_cases eq : x j = y j
    · apply h
      intro i hi
      by_cases z : i = j
      · exact z.symm ▸ eq
      · exact agree i (by omega)
    rw [← l.inv x, ← r.inv y]
    apply h
    intro i hi
    rw [pivot x i (by omega)]
    have u := r.lead i x y (fun k hk => agree k (by omega))
    by_cases z : i = j
    · subst i
      have flip (a b c d : Bool) (w : (a ^^ b) = (c ^^ d)) (ne : c ≠ d) :
          (a ^^ true) = b := by
        cases a <;> cases b <;> cases c <;> cases d <;> simp at w ne ⊢
      rw [show shift j x j = true by simp [shift,hx]]
      exact flip _ _ _ _ u eq
    · have v : R x i = R y i := by simpa [agree i (by omega)] using u
      simp [shift,show ¬j ≤ i by omega,v]

theorem evenStep (p : Probes b f) (pos : 0 < b) (other : Outside f)
    (h : Reads (2*b+3) f) : Reads (2*b+2) f := by
  have l := (p.one pos (Nat.le_refl _)).chain (p.one (a:=1) (by omega) pos)
  have r := p.two (a:=1) (c:=b) (by omega) pos pos (Nat.le_refl _)
  apply shorten (by omega) (l.chain l) (r.chain r) _ other h
  intro x i _
  rw [square,show 1+b+(1+b) = 2*b+2 by omega]
  rfl

theorem highPivot {a d c e : Nat} (hd : a < d) (hc : a < c) (he : a < e)
    (s : a+d = c+e) (x : Series) (i : Nat) (hi : i ≤ a+d+a) :
    bin e (bin c (tri a d x)) i =
    (bin d (bin a (tri c e x)) i ^^ shift (a+d+a) x i) := by
  rw [cross, cross, ← s, commute c e a d]
  have z (k : Nat) (hk : a < k) : shift (a+d+k) x i = false := by
    simp [shift,show ¬a+d+k ≤ i by omega]
  have u (t w : Nat) : shift (a+d) (tri t w x) =
      add (add (shift (a+d) x) (shift (a+d+t) x)) (shift (a+d+w) x) := by
    rw [tri_poly,shift_sum,shift_sum,shifts,shifts]
  rw [u,u]
  simp [add,z d hd,z c hc,z e he]

theorem regularStep (p : Probes b f) (other : Outside f)
    (h : Reads (2*b+2) f) (ok : b = 5 ∨ 7 ≤ b) : Reads (2*b+1) f := by
  let a := (b+2)/2
  let d := 2*b+1-2*a
  have gap : a+2 ≤ d := by dsimp [d,a]; omega
  have lim : d ≤ b := by dsimp [d,a]; omega
  have pos : 0 < a := by dsimp [a]; omega
  let c := a+1
  let e := d-1
  have hc : a < c := by omega
  have he : a < e := by omega
  have s : a+d = c+e := by omega
  have t : a+d+a = 2*b+1 := by omega
  have l := (p.one (a:=e) (by omega) (by omega)).chain
    ((p.one (a:=c) (by omega) (by omega)).chain
      (p.two (a:=a) (c:=d) pos (by omega) (by omega) lim))
  have r := (p.one (a:=d) (by omega) lim).chain
    ((p.one (a:=a) pos (by omega)).chain
      (p.two (a:=c) (c:=e) (by omega) (by omega) (by omega) (by omega)))
  apply shorten (by omega) l r _ other h
  intro x i hi
  rw [← t]
  exact highPivot (by omega) hc he s x i (by omega)

theorem oddStep (p : Probes b f) (size : 3 ≤ b) (other : Outside f)
    (h : Reads (2*b+2) f) : Reads (2*b+1) f := by
  by_cases ok : b = 5 ∨ 7 ≤ b
  · exact regularStep p other h ok
  have casesB : b = 3 ∨ b = 4 ∨ b = 6 := by omega
  rcases casesB with rfl | rfl | rfl
  · have l := (p.one (a:=2) (by decide) (by decide)).chain
      ((p.two (a:=1) (c:=3) (by decide) (by decide) (by decide) (by decide)).chain
        (p.two (a:=2) (c:=3) (by decide) (by decide) (by decide) (by decide)))
    have r := p.one (a:=1) (by decide) (by decide)
    apply shorten (by decide) l r _ other h
    intro x i hi
    rw [small3]
    have z : shift 8 x i = false := by simp [shift,show ¬8 ≤ i by omega]
    change (bin 1 x i ^^ (shift 7 x i ^^ shift 8 x i)) = _
    rw [z,Bool.xor_false]
  · have l := (p.one (a:=2) (by decide) (by decide)).chain
      ((p.two (a:=1) (c:=3) (by decide) (by decide) (by decide) (by decide)).chain
        (p.two (a:=1) (c:=4) (by decide) (by decide) (by decide) (by decide)))
    have r := p.two (a:=3) (c:=4) (by decide) (by decide) (by decide) (by decide)
    apply shorten (by decide) l r _ other h
    intro x i _
    rw [small4]; rfl
  · have l := (p.two (a:=1) (c:=2) (by decide) (by decide) (by decide) (by decide)).chain
      ((p.two (a:=4) (c:=5) (by decide) (by decide) (by decide) (by decide)).chain
        (p.two (a:=3) (c:=6) (by decide) (by decide) (by decide) (by decide)))
    have r := (p.one (a:=1) (by decide) (by decide)).chain
      ((p.one (a:=2) (by decide) (by decide)).chain (p.one (a:=5) (by decide) (by decide)))
    apply shorten (by decide) l r _ other h
    intro x i _
    rw [small6]; rfl

theorem extraTwo (p : Probes b f) (size : 3 ≤ b) (other : Outside f)
    (h : Reads (2*b+3) f) (x y : Series) (hx : x 0 = true) (hy : y 0 = true) :
    f x = f y := by
  have k := oddStep p size other (evenStep p (by omega) other h)
  exact halfRank (2*b+1) b (by omega) f k (fun i hi li z _ => p.low i hi li z)
    (fun i hi li z _ => p.pair i b hi (by omega) li (by omega) z) x y hx hy

theorem rankCutoff (r v : Nat) (hr : 6 ≤ r) (hv : r < v) :
    3 ≤ r/2 ∧ v/(v-r) ≤ 2*(r/2)+2 := by
  have le : r/(v-r) ≤ r := Nat.div_le_self _ _
  rw [show v/(v-r) = (r+(v-r))/(v-r) by congr 1; omega, Nat.add_div_right _ (by omega)]
  omega

theorem higherTests {r v : Nat} (hr : 6 ≤ r) (hv : r < v)
    (p : Probes (r/2) f) (other : Outside f) (h : Reads (v/(v-r)+1) f)
    (x y : Series) (hx : x 0 = true) (hy : y 0 = true) : f x = f y := by
  obtain ⟨size,bound⟩ := rankCutoff r v hr hv
  exact extraTwo p size other (fun a c e => h a c (fun i hi => e i (by omega))) x y hx hy


/-- An action rule for a nonzero factor. Multiplication by a probe
scales the function by its value on that probe. -/
def seriesOne : Series := fun i => decide (i = 0)
variable {C : Type} [One C] [Mul C]

structure Response (n : Nat) (H : Series → C) : Prop where
  unit : H seriesOne = 1
  precision : ∀ x y, x 0 = true → y 0 = true → Agree n x y → H x = H y
  binRule : ∀ i, 0 < i → ∀ x, x 0 = true → H (bin i x) = H (bin i seriesOne) * H x
  triRule : ∀ i j, 0 < i → 0 < j → ∀ x, x 0 = true →
    H (tri i j x) = H (tri i j seriesOne) * H x

theorem compare {n : Nat} {H K : Series → C}
    (cancel : ∀ x y z : C, x*y = x*z → y = z)
    (hh : Response n H) (hk : Response n K) (size : 3 ≤ b) (bound : n ≤ 2*b+3)
    (low : ∀ i, 0 < i → i ≤ b → H (bin i seriesOne) = K (bin i seriesOne))
    (pair : ∀ i j, 0 < i → 0 < j → i ≤ b → j ≤ b →
      H (tri i j seriesOne) = K (tri i j seriesOne))
    (x : Series) (hx : x 0 = true) : H x = K x := by
  let g : Series → Prop := fun u => u 0 = true → H u = K u
  have p : Probes b g := by
    constructor
    · intro i hi li z
      apply propext
      simp only [g,bin_fix hi]
      exact ⟨fun e z0 => cancel _ _ _ (by
        simpa only [hh.binRule i hi z z0,hk.binRule i hi z z0,low i hi li] using e z0),
        fun e z0 => by rw [hh.binRule i hi z z0,hk.binRule i hi z z0,low i hi li,e z0]⟩
    · intro i j hi hj li lj z
      apply propext
      simp only [g,tri_fix hi hj]
      exact ⟨fun e z0 => cancel _ _ _ (by
        simpa only [hh.triRule i j hi hj z z0,hk.triRule i j hi hj z z0,
          pair i j hi hj li lj] using e z0),
        fun e z0 => by rw [hh.triRule i j hi hj z z0,hk.triRule i j hi hj z z0,
          pair i j hi hj li lj,e z0]⟩
  have out : Outside g := by intro a c ha hc; simp [g,ha,hc]
  have trunc : Reads (2*b+3) g := by
    intro a c e
    have h0 := e 0 (by omega)
    cases ha : a 0 with
    | false => exact out a c ha (h0.symm.trans ha)
    | true =>
      have hc := h0.symm.trans ha
      have eq : Agree n a c := fun i hi => e i (by omega)
      simp only [g,ha,hc,hh.precision a c ha hc eq,hk.precision a c ha hc eq]
  have result : g x := by
    rw [extraTwo p size out trunc x seriesOne hx (by rfl)]
    exact fun _ => hh.unit.trans hk.unit.symm
  exact result hx

theorem fifthDescent (p : Probes 2 f) (other : Outside f)
    (h : Reads 7 f) : Reads 6 f :=
  evenStep p (by decide) other h

#print axioms fifthDescent
#print axioms compare

#print axioms extraTwo
#print axioms higherTests
end LongProbes
