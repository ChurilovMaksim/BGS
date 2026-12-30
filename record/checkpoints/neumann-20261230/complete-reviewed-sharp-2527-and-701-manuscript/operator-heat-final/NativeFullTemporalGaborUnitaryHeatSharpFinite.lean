import Std
/- Finite arithmetic skeleton of the compound-Poisson clock, full chart and energy principles.
   No infinite-dimensional heat/Egorov asymptotic is claimed formalized. -/
namespace BGS.NativeFullTemporalGaborUnitaryHeatSharpFinite
theorem bernoulliTwo (r v : Int) :
  (r+(1-r)*v)^2=r^2+2*r*(1-r)*v+(1-r)^2*v^2 := by grind
theorem covarianceTrace (x y : Int) :
  (x+y)^2+(x-y)^2=2*(x^2+y^2) := by grind
theorem localDefectFactor (x : Int) :
  1-x^2=(1-x)*(1+x) := by grind
theorem telescopingLoss (a b c d : Int) :
  (a-b)+(b-c)+(c-d)=a-d := by grind
theorem twoShoreCenter (n e b : Int) :
  n*(b-e)=n*b-n*e := by grind
theorem poissonNoJumpSplit (a b : Int) : a+b-a=b := by grind
theorem positiveLaplaceControl : (3:Nat)*3-2*4=1 := by decide
theorem blockInterior (i j h n : Nat) (hi : i≤h) (hj : n≤j+h) :
  n≤j-i+2*h := by omega
theorem uniformWeakDenominator (x : Nat) : 2*x≤1+x*x := by cases x with | zero => decide | succ y => simp [Nat.succ_mul, Nat.mul_succ]; omega
theorem strongFloorBudget (whole rem len : Nat) (h : rem<len) :
  whole*len+rem≤whole*len+len := by omega
theorem fixedCalendar : (3:Nat)*7+5=26 := by decide
theorem noHistoryReplacement : (2:Nat)^9=512 := by decide
theorem delayedNormWitness : (5:Nat)*5=25 ∧ (2:Nat)^5=32 := by decide
end BGS.NativeFullTemporalGaborUnitaryHeatSharpFinite
