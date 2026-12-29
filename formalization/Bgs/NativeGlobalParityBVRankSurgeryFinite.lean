import Lean

/-! Finite rank and equal-pair bookkeeping, not a formalization of BV convergence, spectral statistics, or the physical BGS conjecture. -/
namespace Bgs.NativeGlobalParityBVRankSurgeryFinite

theorem twoCombsAndReservoir (q k r : Nat) (hq : 2*q*k≤r) :
  2*q*k+(r-2*q*k)=r := by omega

theorem orientationalForwardPairs (q k : Nat) : q*(k*k)=(q*k)*k := by
  simp [Nat.mul_assoc]

theorem rankScaleSquared (q k : Nat) : (q*k)^2=q*(q*k*k) := by
  simp [Nat.pow_succ,Nat.mul_comm,Nat.mul_left_comm]

theorem preservingGram (m α : Rat) : (1-α)*m+α*m=m := by grind

theorem determinantFirstCoordinate (x h n : Rat) : 2*n*(x+h)-2*n*x=2*n*h := by grind

theorem oppositeCommonShift (first second h q k : Rat) :
  q*k*(first+h)+q*k*(second-h)=q*k*(first+second) := by grind

theorem autocorrelationExpansion (a b c d : Rat) :
  a*b-c*d=(a-c)*b+c*(b-d) := by grind

theorem powerDifference (a b : Rat) : a^2-b^2=(a-b)*(a+b) := by grind

theorem differenceEnergyRemainder (a b : Rat) : 2*(a^2+b^2)-(a-b)^2=(a+b)^2 := by grind

theorem twoCopiesNormalized (n h : Nat) : (2*n)*h=2*(n*h) := Nat.mul_assoc 2 n h

theorem sampleGramLower (a : Rat) (h : 25/100≤a) : 20/100≤a-5/100 := by grind

end Bgs.NativeGlobalParityBVRankSurgeryFinite
