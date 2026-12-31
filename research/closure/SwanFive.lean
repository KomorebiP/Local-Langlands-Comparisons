import Std
/-! Finite label comparison at Swan five. All powers refer to zeta_8 unless
    the modulus 64 is displayed. No local Fourier identity is assumed as a Lean axiom. -/
namespace SwanFive
abbrev Labels := Fin 8 × Fin 2

/-- A split label is (j,b), with a determined by the parity of j. -/
def relabel (x : Labels) : Labels :=
  let i := x.1.val
  let a := i%2
  let b := (a+x.2.val)%2
  let j := if a = 0 then i+4*(1-b) else 12-i
  (⟨j%8, by omega⟩, ⟨b, by unfold b; omega⟩)

def inverse (l : Labels) : Labels :=
  let j := l.1.val
  let a := j%2
  let b := l.2.val
  let i := if a = 0 then j+4*(1-b) else 12-j
  (⟨i%8, by omega⟩, ⟨(a+b)%2, by omega⟩)

/-- Exponent of the inverse principal character on 1+a w+d w². -/
def detPhase (x : Labels) : Nat :=
  let i := x.1.val
  let d := x.2.val
  let e := if i%2 = 0 then 2*d*i else if d = 0 then i else 12-i
  (24-e)%8

def standard (l : Labels) : Nat :=
  (5*l.1.val*(l.1.val%2 + 2*l.2.val))%8

/-- v = zeta^e for e in {2,6}. -/
def cubic (l : Labels) (e : Nat) : Nat :=
  let j := l.1.val
  let b := l.2.val
  (16-j+e*b+4*b*(1+j%2)-e)%8

def recover (p q : Nat) : Labels :=
  let b := if p = q then 1 else 0
  let j := (16+2*b+4*b*(1+p%2)-2-p)%8
  (⟨j, by unfold j; omega⟩, ⟨b, by unfold b; split <;> decide⟩)

set_option maxRecDepth 8192
set_option maxHeartbeats 1000000

theorem twoSided :
    ∀ x : Labels, inverse (relabel x) = x ∧ relabel (inverse x) = x := by
  simp only [Prod.forall]
  decide

theorem power :
    ∀ x : Labels, (3*detPhase x)%8 = standard (relabel x) := by
  simp only [Prod.forall]
  decide

theorem cubicInverse :
    ∀ l : Labels, recover (cubic l 2) (cubic l 6) = l := by
  simp only [Prod.forall]
  decide

theorem separate (x y : Labels)
    (hp : cubic x 2 = cubic y 2) (hq : cubic x 6 = cubic y 6) : x = y := by
  calc
    x = recover (cubic x 2) (cubic x 6) := (cubicInverse x).symm
    _ = recover (cubic y 2) (cubic y 6) := by rw [hp,hq]
    _ = y := cubicInverse y

/-- 5 is its own inverse modulo 8, hence a prescribed centered eighth
    root is reached by a unique twist. -/
theorem centeredTwist (u v : Nat) (h : u%8 = v%8) :
    ∃ k : Nat, k < 8 ∧ (u+40*k)%64 = v%64 ∧
      ∀ j : Nat, j < 8 → (u+40*j)%64 = v%64 → j = k := by
  refine ⟨(5*(v%64+64-u%64)/8)%8, ?_, ?_, ?_⟩
  · omega
  · omega
  · intro j hj hv
    omega

#print axioms twoSided
#print axioms power
#print axioms cubicInverse
#print axioms separate
#print axioms centeredTwist
end SwanFive

