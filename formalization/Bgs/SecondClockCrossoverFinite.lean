import Lean

/-! Native second-clock polynomial, inverse Cayley numerators and coprimality
of the modular denominators. No semiclassical error or spectral limit is in Lean. -/
namespace Bgs.SecondClockCrossoverFinite

def first (a b : Int) := 4*a-6*b
def second (a b : Int) := -3*a+4*b
def phase (a b : Int) := 3*(2*b*b-a*a)

/-- Eight times the two coordinates of the inverse of `I-S²` applied to v. -/
theorem inverseFirst (a b : Int) : -16*(first a b)-24*(second a b) = 8*a := by
  simp [first,second]; omega

theorem inverseSecond (a b : Int) : -12*(first a b)-16*(second a b) = 8*b := by
  simp [first,second]; omega

/-- From `S²w=w-v`: the numerator of half the symplectic product is `P(v)`. -/
theorem cayleyPhase (a b : Int) : a*(second a b)-b*(first a b)=phase a b := by
  simp [first, second, phase]; grind

/-- The two modular inverse signs on the actual 41-power tower. -/
theorem residues (n : Nat) : 41^(2*n)%16=1 ∧ 41^(2*n+1)%16=9 := by
  induction n with
  | zero => decide
  | succ n ih =>
    have he : 2*(n+1)=2*n+2 := by omega
    obtain ⟨h0,_⟩:=ih
    have h : 41^(2*(n+1))%16=1 := by
      rw [he, Nat.pow_add, Nat.mul_mod, h0]
    constructor
    · exact h
    · rw [Nat.pow_succ, Nat.mul_mod, h]

end Bgs.SecondClockCrossoverFinite
#print axioms Bgs.SecondClockCrossoverFinite.inverseFirst
#print axioms Bgs.SecondClockCrossoverFinite.inverseSecond
#print axioms Bgs.SecondClockCrossoverFinite.cayleyPhase
#print axioms Bgs.SecondClockCrossoverFinite.residues
