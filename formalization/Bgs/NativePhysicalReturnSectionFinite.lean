import Lean

/-! Finite real-algebraic section Jacobian, orientation and translated count kernels. -/
namespace Bgs.NativePhysicalReturnSectionFinite

theorem normalJacobian (a b c d : Rat) :
  a*(-d)-b*(-c)=(-b)*(-c)+a*(-d) := by grind

theorem changeOrientation (a b c d : Rat) :
  (-a)*(-d)-(-b)*(-c)=-(a*(-d)-b*(-c)) := by grind

theorem unfoldedReturnAbove (k : Int) : (2*k+1)-1=2*k := by omega

theorem unfoldedReturnBelow (k : Int) : (2*k-1)+1=2*k := by omega

theorem partitionTerminalCost (a b c m : Nat) (hab : a≤m) (hc : c≤m) :
  a+b+c≤b+2*m := by omega

theorem zeroOrderOddTangent : (0:Rat)^3=0 ∧ 3*(0:Rat)^2=0 ∧ 3*2*(0:Rat)=0 ∧ 3*2*(1:Rat)≠0 := by grind

end Bgs.NativePhysicalReturnSectionFinite
