import Std
/- Finite normalization, Fejér plateau and singular-rank bookkeeping only. -/
namespace BGS.NativeMovingWeylNonflatFinite
theorem plateauDenominator (r d : Int) :
  2*(2*r-d)-2*(r-d)=2*r := by grind
theorem dualFilterBudget : (2+1:Nat)*(2+1)=9 := by decide
theorem mixedNormBudget : (1:Nat)+9=10 := by decide
theorem supportDifference (r a b : Int) (ha : -2*r≤a) (hb : b≤2*r) :
  -4*r≤a-b := by omega
theorem twoCoordinates (r : Int) : (4*r)^2+(4*r)^2=32*r^2 := by grind
theorem nineRControl (R : Nat) (h : 2≤R) : 2*(R+1)≤3*R := by omega
theorem purityPartial (n r : Int) : n*r-r*r=r*(n-r) := by grind
theorem fullFlatGuard (n : Int) : n*n-n*n=0 := by omega
theorem halfRankGuard : (17:Nat)*8-8*8=8*(17-8) := by decide
theorem squaredProductBudget (s x : Int): (10*s*x)^2=100*s^2*x^2 := by grind
theorem spectralWindowSlack (a b k : Nat) (h : a≤b+k) (g : 2*k≤a) : a≤2*b := by omega
end BGS.NativeMovingWeylNonflatFinite
