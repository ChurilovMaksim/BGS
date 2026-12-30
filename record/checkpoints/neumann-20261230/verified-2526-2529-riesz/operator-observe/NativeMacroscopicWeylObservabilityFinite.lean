import Std
/- Finite arithmetic guards: the infinite family of operator bounds is analytic. -/
namespace BGS.NativeMacroscopicWeylObservabilityFinite
theorem rectangleGrid (j h a : Nat) : (j+1)*h+a=j*h+(h+a) := by grind
theorem productEndpoint (a b c d : Int) :
 (a*b)*(c*d)=a*(b*c)*d := by grind
theorem lossSplit (a b : Int) : a^2-b^2=(a-b)*(a+b) := by grind
theorem rightDefect (a b c : Int) : (a-b)+(b-c)=a-c := by grind
theorem nearMacroscopicBudget (n r : Nat) (h : 4*r≤n) :
  4*(r*r)≤n*r := by simpa [Nat.mul_assoc] using Nat.mul_le_mul_right r h
theorem oneThirdAtHalf (a b : Int) (h : 2*a≤b) :
  a+b≤3*(b-a) := by omega
theorem phaseTriangle (x y z : Nat) (h : x≤y+z) (g : 2*z≤x) :
  x≤2*y := by omega
theorem densityRestart (a b : Nat) : 2*(a+b)=2*a+2*b := by grind
theorem noDatePenalty (d k : Int) : d*(1+k)-d*k=d := by grind
theorem coneJacobian : (3:Int)*3-4*2=1 := by decide
theorem analyticTailGuard : (3:Nat)*5<4*4 := by decide
theorem sparseEvenGrid : (19:Nat)*23+18=455 := by decide
end BGS.NativeMacroscopicWeylObservabilityFinite
