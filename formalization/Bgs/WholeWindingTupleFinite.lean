import Std
/-! Exact two-variable generalized energy pencil and cardinal accounting; no analytic limits. -/
namespace Bgs.WholeWindingTupleFinite

theorem pairEnergyGramDet (a b c d : Int) :
  (a^2+c^2)*(b^2+d^2)-(a*b+c*d)^2=(a*d-b*c)^2 := by grind

theorem sumOfTwoSquareKernels (u v : Int) (h : u^2+v^2=0) :
    u^2=0 ∧ v^2=0 := by
  have p:=Int.sq_nonneg u
  have q:=Int.sq_nonneg v
  omega

theorem positiveGeneralizedDet (a b d p q r k t : Int) :
  (p^2*(a-k*t))*(q^2*(a-k*t)+2*q*r*b+r^2*(d-k*t))-
    (p*q*(a-k*t)+p*r*b)^2=
    (p*r)^2*((a-k*t)*(d-k*t)-b^2) := by grind

theorem jointDefectNotSeparateFixers :
    ((1:Int)*0-0^2=0) ∧ (0*1-0^2=0) ∧ ((1+0)*(0+1)-(0+0)^2=1) := by decide

theorem commonTupleNeighborhood (a b c : Nat) (hab : a+b≤c) : a≤c ∧ b≤c := by omega

theorem averagedEnergyTwoTarget (a b : Int) : (a-b)^2≤2*(a^2+b^2) := by
  have q:=Int.sq_nonneg (a+b)
  have e : 2*(a^2+b^2)-(a-b)^2=(a+b)^2 := by grind
  omega

theorem actualWindingCount (r : Nat) : (2*r+1)^2=4*r*r+4*r+1 := by grind

theorem quantifiedTwoTupleBlocks (n k : Nat) : (2*k*n^2)^2=4*k^2*n^4 := by grind

theorem oneClockPowerAccount (a b c d : Nat) (h₁ : a≤b) (h₂ : c≤d) :
  a*c≤b*d := Nat.mul_le_mul h₁ h₂

theorem determinantDegreeBound (r s : Nat) : 4*s*r+r=(4*s+1)*r := by grind

end Bgs.WholeWindingTupleFinite
