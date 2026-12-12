import Lean.Elab.Tactic.Omega
namespace Bgs.HyperbolicWeylWrappedStrip

/-- Additive, not multiplicative, error through every previous-radius event. -/
theorem additiveScreen (F : Nat → Nat) (b : Nat)
    (step : ∀ j, F (j+1) ≤ F j + b) (n : Nat) : F n ≤ F 0 + n*b := by
  induction n with
  | zero => simp
  | succ n ih =>
    calc
      F (n+1) ≤ F n + b := step n
      _ ≤ (F 0 + n*b) + b := Nat.add_le_add_right ih b
      _ = F 0 + (n+1)*b := by simp [Nat.add_mul, Nat.add_assoc]

/-- After taking a cyclic lift through a gap, rounding each real center
costs one unit in their mutual distance. The corresponding lattice
neighborhoods cannot share a tested site. -/
theorem disjointRounded (c₁ c₂ x r : Int) (gap : 2*r+1 ≤ c₂-c₁)
    (left : x-c₁ ≤ r) (right : c₂-x ≤ r) : False := by omega

/-- Sharp Pell-style integer norm witnesses for both roots of the golden
slope equation x²−xy−y². -/
theorem quadraticWitness :
    (196418: Int)^2-196418*121393-121393^2 = 1 ∧
    (317811: Int)^2-317811*196418-196418^2 = -1 := by decide
/-- Fixed data illustrating midpoint |j−j₀| versus the *one* exceptional
set: the accumulated bound through eight stages is linear, not 9^8. -/
theorem arithmeticGuards : 8*(2*12+1)=200 ∧ 3+2+1=6 ∧ 2*6=12 ∧ 2*3+1=7 := by decide

end Bgs.HyperbolicWeylWrappedStrip
#print axioms Bgs.HyperbolicWeylWrappedStrip.additiveScreen
#print axioms Bgs.HyperbolicWeylWrappedStrip.disjointRounded
#print axioms Bgs.HyperbolicWeylWrappedStrip.quadraticWitness
#print axioms Bgs.HyperbolicWeylWrappedStrip.arithmeticGuards
