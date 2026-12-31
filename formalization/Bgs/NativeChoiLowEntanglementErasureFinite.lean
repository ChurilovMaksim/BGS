import Std
/- Finite arithmetic guard only; no entropy or spectral-limit proof claimed. -/
namespace BGS.NativeChoiLowEntanglementErasureFinite
theorem tripleBudget (l r m : Nat) : (l*r)*(m+1)=l*r*m+l*r := by grind
theorem secondShoreCost (m c h : Nat) : (m+c)*h=m*h+c*h := by grind
theorem jointDraw (p a b : Int) : p*a+(1-p)*b=b+p*(a-b) := by grind
theorem twoMargins (x y : Int) : (x+y)^2=x^2+2*x*y+y^2 := by grind
theorem conditionalCommonPart (x y z : Int) : (x+y)-(x+z)=y-z := by omega
theorem fullRankExclusion : (41:Nat)*1=41 := by decide
theorem phaseErrorSlack (a b : Nat) (h : 2*a≤b) : a≤b := by omega
theorem fourCostAbsorb (b n q : Nat) (h : 8*b≤n*q) : 4*b≤n*q := by omega
theorem coordinateDifference (x y z : Int) : (x-y)+(y-z)=x-z := by omega
theorem finiteDateCount : (5:Nat)*4*3=60 ∧ (4:Nat)^3=64 := by decide
end BGS.NativeChoiLowEntanglementErasureFinite
