import Lean
namespace Bgs.NativeLosslessCollisionApproximateEntanglementBreakingLogTimeFinite
/-! Finite singular-count arithmetic and omitted-factor count only. -/
theorem singularCountBound (n k epsSq : Nat) (he : 1≤epsSq) (h : k*epsSq≤n) :
    k≤n := by
  have h1 := Nat.mul_le_mul_left k he
  simpa using Nat.le_trans h1 h

theorem exponentMargin : (3 : Nat)>2 := by decide
end Bgs.NativeLosslessCollisionApproximateEntanglementBreakingLogTimeFinite
#print axioms Bgs.NativeLosslessCollisionApproximateEntanglementBreakingLogTimeFinite.singularCountBound
