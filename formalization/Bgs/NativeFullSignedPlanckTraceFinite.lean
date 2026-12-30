import Std
/- Finite trace and cone identities used by the unnormalized contact theorem.
   The transfer expansion, coarea theorem and asymptotic limit are analytic
   statements in the manuscript, not claimed mechanically formalized. -/
namespace BGS.NativeFullSignedPlanckTraceFinite
theorem detOfIminus (a b c d : Int) (h : a*d-b*c=1) :
  (1-a)*(1-d)-b*c=2-a-d := by grind
theorem reciprocalShift (x : Int) : (4+x)*(4-x)+x*x=16 := by grind
theorem fourRoots (i j : Nat) :
  (2*i+4*j)%2=0 ∧ (2*i+2*j)%2=0 := by omega
theorem bareUnimodularHalf : (1:Int)*1-(-2)*(-1) = -1 := by decide
theorem fourthOrderCount : (3:Nat)*3+3=12 ∧ 2*3+2=8 := by decide
theorem cubicPowerBudget : (2:Nat)+3*4=14 ∧ 4*4=16 := by decide
theorem fixedOneClock : (3:Int)+3-2=4 := by decide
theorem traceDerivative (x : Int) :
  0*(3:Int)+0*(-2)+x*(-4)+0*3 = -4*x := by grind
theorem evenFourierHessian : (2:Int)*(6^2+8^2)=200 := by decide
theorem positiveSlope : (4:Int)*40=16*10 := by decide
theorem bellSlope : (5:Int)*2=10 ∧ 15*1000<5*3141 ∧ 5*3142<16*1000 := by decide
theorem flowRemainder : (10^13:Nat)*10^40 <10^79 := by decide
theorem weightedSignedProduct (a b : Int) :
  (1-a)*(1-b)-1 = -a-b+a*b := by grind
theorem floorVsBell (n f b : Int) :
  n*(-f+b)+(f-1)=(-n*f+n*b)+f-1 := by grind
end BGS.NativeFullSignedPlanckTraceFinite
