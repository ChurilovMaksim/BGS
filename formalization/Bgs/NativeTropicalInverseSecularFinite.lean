import Lean

/-! Quadratic tropical geometry and integer root-index counts only. No
formal claim for the transcendence estimate, Rouche or unheated BGS. -/
namespace Bgs.NativeTropicalInverseSecularFinite
theorem completeSquare (x v : Rat) :
 (1+v)^2/4-(x*(1-x)+v*x)=(x-(1+v)/2)^2 := by grind

theorem relativeExponent (n j l : Int) :
 (j-1+l)*(n-(j-1+l))-(j-1)*(n-(j-1))-l*(n-2*j+1) = -l*(l-1) := by grind

theorem gapPositive (l : Int) (h : 2≤l) : 2*(1+l) ≤3*l*(l-1) := by
 have hp : 0 ≤ l-2 := by omega
 have hq : 0 ≤ 3*l+1 := by omega
 have hm := Lean.Grind.OrderedRing.mul_nonneg hp hq
 grind

theorem gapNegative (l : Int) (h : l≤ -1) : 2*(1-l)≤3*l*(l-1) := by
 have hp : 0 ≤ -l-1 := by omega
 have hm := Lean.Grind.OrderedRing.mul_nonneg hp hp
 grind

theorem oddCentral (m : Int) : (2*m+1)-2*(m+1)+1=0 := by grind

theorem interiorMesh (x a : Rat) (h : (x-a)^2 ≤1/16) :
 a*(2*x-a) ≥ x^2-1/16 := by grind

theorem secantUpper (x a e d k : Rat) (h1 : x*d ≤ a*d+2*e+k) :
 x*d-a*d≤2*e+k := by grind

theorem centralPower (m : Int) : (2*m+1)^2/4 = m*(m+1) := by
 have h : (2*m+1)^2=4*(m*(m+1))+1 := by grind
 omega
end Bgs.NativeTropicalInverseSecularFinite
